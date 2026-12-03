package com.example.tdd;

import java.math.BigDecimal;
import java.math.RoundingMode;

/** Exercise 1 in BUSINESS_RULES.md. */
public class DiscountCalculator {

    private static final BigDecimal MID_TIER_MINIMUM = new BigDecimal("50.00");
    private static final BigDecimal TOP_TIER_MINIMUM = new BigDecimal("100.00");
    private static final BigDecimal MID_TIER_RATE = new BigDecimal("0.05");
    private static final BigDecimal TOP_TIER_RATE = new BigDecimal("0.10");
    private static final String PROMO_CODE = "SAVE10";
    private static final BigDecimal PROMO_MINIMUM = new BigDecimal("20.00");
    private static final BigDecimal PROMO_AMOUNT = new BigDecimal("10.00");
    private static final int CURRENCY_SCALE = 2;

    // The rules also cap the discount at the cart total. No valid input can exceed it, so no test
    // can drive that code and it is left out.
    public BigDecimal calculateDiscount(BigDecimal cartTotal, int itemCount, String promoCode) {
        if (cartTotal == null || cartTotal.signum() <= 0 || itemCount <= 0) {
            return currency(BigDecimal.ZERO);
        }
        return currency(volumeDiscount(cartTotal).add(promoDiscount(cartTotal, promoCode)));
    }

    private BigDecimal volumeDiscount(BigDecimal cartTotal) {
        if (cartTotal.compareTo(TOP_TIER_MINIMUM) >= 0) {
            return cartTotal.multiply(TOP_TIER_RATE);
        }
        if (cartTotal.compareTo(MID_TIER_MINIMUM) >= 0) {
            return cartTotal.multiply(MID_TIER_RATE);
        }
        return BigDecimal.ZERO;
    }

    private BigDecimal promoDiscount(BigDecimal cartTotal, String promoCode) {
        boolean applies = promoCode != null
                && PROMO_CODE.equalsIgnoreCase(promoCode.strip())
                && cartTotal.compareTo(PROMO_MINIMUM) >= 0;
        return applies ? PROMO_AMOUNT : BigDecimal.ZERO;
    }

    private BigDecimal currency(BigDecimal value) {
        return value.setScale(CURRENCY_SCALE, RoundingMode.HALF_UP);
    }
}
