package com.Group13_65CNTT.AutoGarage.billing.util;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

class VietQrPayloadTest {

    @Test
    @DisplayName("CRC-16/CCITT-FALSE khớp giá trị chuẩn của chuỗi 123456789")
    void crcMatchesStandardCheckValue() {
        assertThat(VietQrPayload.crc16("123456789")).isEqualTo("29B1");
    }

    @Test
    @DisplayName("Chuỗi VietQR có đủ trường Napas, độ dài đúng và CRC ở cuối")
    void payloadHasNapasFieldsAndChecksum() {
        String payload = VietQrPayload.build("970422", "09639438720811", 1350000, "Thanh toan INV1");

        assertThat(payload).isEqualTo(
                "000201" + "010212"
                        + "3858" + "0010A000000727" + "0128" + "0006970422" + "011409639438720811" + "0208QRIBFTTA"
                        + "5303704" + "54071350000" + "5802VN"
                        + "6219" + "0815Thanh toan INV1"
                        + "6304" + VietQrPayload.crc16(payload.substring(0, payload.length() - 4)));
        assertThat(payload).hasSize(payload.indexOf("6304") + 8);
    }

    @Test
    @DisplayName("Nội dung bỏ dấu, gộp mã hóa đơn, biển số và tên chủ xe in hoa")
    void descriptionIsAsciiWithInvoicePlateAndOwner() {
        assertThat(VietQrPayload.description("INV-C70426E0", "30K-123.45", "Nguyễn Thị Đào"))
                .isEqualTo("Thanh toan INVC70426E0 30K12345 NGUYEN THI DAO");
    }

    @Test
    @DisplayName("Nội dung dài quá 50 ký tự thì cắt phần tên, giữ mã hóa đơn và biển số")
    void longDescriptionCutsOwnerName() {
        String note = VietQrPayload.description("INV-C70426E0", "30K-123.45",
                "Tôn Nữ Hoàng Phương Thảo Nguyên Khánh Linh");
        assertThat(note).hasSizeLessThanOrEqualTo(VietQrPayload.MAX_DESCRIPTION_LENGTH)
                .startsWith("Thanh toan INVC70426E0 30K12345 TON NU");
    }

    @Test
    @DisplayName("Thiếu biển số hoặc tên thì vẫn có nội dung hợp lệ")
    void missingPartsAreSkipped() {
        assertThat(VietQrPayload.description("INV-1", null, null)).isEqualTo("Thanh toan INV1");
    }
}
