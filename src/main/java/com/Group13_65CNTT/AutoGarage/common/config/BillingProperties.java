package com.Group13_65CNTT.AutoGarage.common.config;

import jakarta.validation.Valid;
import jakarta.validation.constraints.DecimalMax;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;

import lombok.Getter;
import lombok.Setter;

import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.validation.annotation.Validated;

import java.math.BigDecimal;

/** One VAT rate for estimates and invoices, and the VietQR account that receives customer transfers. */
@Getter
@Setter
@Validated
@ConfigurationProperties("garage.billing")
public class BillingProperties {
    @NotNull
    @DecimalMin("0")
    @DecimalMax("100")
    private BigDecimal vatRatePercent = new BigDecimal("8");

    @Valid
    @NotNull
    private VietQr vietqr = new VietQr();

    @Getter
    @Setter
    public static class VietQr {
        /** Napas bank identification number (MB Bank: 970422). */
        @Pattern(regexp = "[0-9]{6}", message = "VietQR bank BIN must have 6 digits")
        private String bankBin = "970422";

        private String bankName = "MB Bank";

        /** Empty means QR payment is not configured. */
        @Pattern(regexp = "[0-9]{0,19}", message = "VietQR account number must be digits")
        private String accountNumber = "";

        private String accountName = "";
    }
}
