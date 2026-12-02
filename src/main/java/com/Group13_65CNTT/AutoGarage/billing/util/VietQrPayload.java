package com.Group13_65CNTT.AutoGarage.billing.util;

import java.nio.charset.StandardCharsets;
import java.text.Normalizer;
import java.util.Locale;

/**
 * Builds a VietQR (Napas 247, EMVCo) payload so any Vietnamese banking app can pre-fill the receiving
 * account, amount and transfer note. Each field is ID(2) + length(2) + value; the payload ends with a
 * CRC-16/CCITT-FALSE checksum over everything before it, including the "6304" tag.
 */
public final class VietQrPayload {
    public static final int MAX_DESCRIPTION_LENGTH = 50;
    private static final String NAPAS_GUID = "A000000727";
    private static final String SERVICE_TO_ACCOUNT = "QRIBFTTA";

    private VietQrPayload() {}

    public static String build(String bankBin, String accountNumber, long amount, String description) {
        String beneficiary = field("00", bankBin) + field("01", accountNumber);
        String merchant = field("00", NAPAS_GUID) + field("01", beneficiary) + field("02", SERVICE_TO_ACCOUNT);
        String body = field("00", "01")
                + field("01", "12")
                + field("38", merchant)
                + field("53", "704")
                + field("54", Long.toString(amount))
                + field("58", "VN")
                + field("62", field("08", description))
                + "6304";
        return body + crc16(body);
    }

    /**
     * Transfer note "Thanh toan <invoice> <plate> <OWNER NAME>" without diacritics. The owner name is cut
     * first when the note is too long, so the invoice code and plate always survive.
     */
    public static String description(String invoiceCode, String plate, String ownerName) {
        String head = ("Thanh toan " + compact(invoiceCode) + " " + compact(plate)).trim();
        String name = ascii(ownerName).toUpperCase(Locale.ROOT);
        String note = name.isEmpty() ? head : head + " " + name;
        return note.length() <= MAX_DESCRIPTION_LENGTH ? note : note.substring(0, MAX_DESCRIPTION_LENGTH).trim();
    }

    /** CRC-16/CCITT-FALSE: polynomial 0x1021, initial value 0xFFFF, upper-case hex. */
    public static String crc16(String data) {
        int crc = 0xFFFF;
        for (byte b : data.getBytes(StandardCharsets.US_ASCII)) {
            crc ^= (b & 0xFF) << 8;
            for (int i = 0; i < 8; i++) {
                crc = (crc & 0x8000) != 0 ? (crc << 1) ^ 0x1021 : crc << 1;
                crc &= 0xFFFF;
            }
        }
        return String.format("%04X", crc);
    }

    /** Letters, digits and single spaces only; Vietnamese accents removed (Đ becomes D). */
    static String ascii(String text) {
        if (text == null) return "";
        String plain = Normalizer.normalize(text.replace('Đ', 'D').replace('đ', 'd'), Normalizer.Form.NFD)
                .replaceAll("\\p{M}+", "");
        return plain.replaceAll("[^A-Za-z0-9 ]", " ").replaceAll(" +", " ").trim();
    }

    private static String compact(String code) {
        return ascii(code == null ? "" : code.replaceAll("[-.\\s]", ""));
    }

    private static String field(String id, String value) {
        return id + String.format("%02d", value.length()) + value;
    }
}
