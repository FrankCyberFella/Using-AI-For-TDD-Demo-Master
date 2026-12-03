package com.example.tdd;

import java.math.BigDecimal;

public record OrderResult(boolean isSuccess, BigDecimal finalAmount, String message) {
}
