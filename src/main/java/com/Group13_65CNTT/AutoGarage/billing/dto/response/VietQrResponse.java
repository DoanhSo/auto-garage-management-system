package com.Group13_65CNTT.AutoGarage.billing.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

import java.math.BigDecimal;

/** VietQR content for one customer transfer; {@code payload} is the text encoded in the QR image. */
@Getter
@Setter
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class VietQrResponse {
    private String payload;
    private String bankName;
    private String bankBin;
    private String accountNumber;
    private String accountName;
    private BigDecimal amount;
    private String description;
}
