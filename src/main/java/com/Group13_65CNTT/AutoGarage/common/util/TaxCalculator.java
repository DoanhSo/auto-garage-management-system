package com.Group13_65CNTT.AutoGarage.common.util;

import java.math.BigDecimal;
import java.math.RoundingMode;

/** VAT on an amount after discount, rounded half-up to whole dong. */
public final class TaxCalculator {
    private static final BigDecimal HUNDRED = BigDecimal.valueOf(100);

    private TaxCalculator() {}

    public static BigDecimal tax(BigDecimal taxableAmount, BigDecimal ratePercent) {
        if (taxableAmount == null || ratePercent == null || taxableAmount.signum() <= 0) {
            return BigDecimal.ZERO.setScale(2);
        }
        return taxableAmount.multiply(ratePercent)
                .divide(HUNDRED, 0, RoundingMode.HALF_UP)
                .setScale(2);
    }
}
