package com.example.tdd;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.math.BigDecimal;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.jupiter.params.provider.NullSource;
import org.junit.jupiter.params.provider.ValueSource;

class DiscountCalculatorTest {

    private final DiscountCalculator calculator = new DiscountCalculator();

    @DisplayName("Volume discount: 0% under $50, 5% from $50, 10% from $100")
    @ParameterizedTest(name = "cart {0} gets {1}")
    @CsvSource({"49.99, 0.00", "50.00, 2.50", "99.99, 5.00", "100.00, 10.00", "150.00, 15.00"})
    void appliesVolumeTiers(String cartTotal, String expected) {
        assertDiscount(expected, cartTotal, 1, null);
    }

    @DisplayName("Half a cent rounds up")
    @ParameterizedTest(name = "cart {0} gets {1}")
    @CsvSource({"50.10, 2.51"})
    void roundsHalfUp(String cartTotal, String expected) {
        assertDiscount(expected, cartTotal, 1, null);
    }

    @DisplayName("SAVE10 adds $10 on carts of at least $20, ignoring case and spaces")
    @ParameterizedTest(name = "cart {0} with [{1}] gets {2}")
    @CsvSource({
        "19.99, SAVE10, 0.00",
        "20.00, SAVE10, 10.00",
        "5.00, SAVE10, 0.00",
        "100.00, '  save10  ', 20.00"
    })
    void appliesPromoCode(String cartTotal, String promoCode, String expected) {
        assertDiscount(expected, cartTotal, 1, promoCode);
    }

    @DisplayName("A missing, blank or unknown code adds nothing")
    @ParameterizedTest(name = "code [{0}]")
    @NullSource
    @ValueSource(strings = {"", "   ", "SAVE20"})
    void ignoresOtherCodes(String promoCode) {
        assertDiscount("10.00", "100.00", 1, promoCode);
    }

    @DisplayName("No discount for a cart total or item count of zero or less")
    @ParameterizedTest(name = "cart {0}, items {1}")
    @CsvSource({"0.00, 1", "-100.00, 1", "100.00, 0", "100.00, -1", ", 1"})
    void returnsZeroForInvalidInput(String cartTotal, int itemCount) {
        assertDiscount("0.00", cartTotal, itemCount, "SAVE10");
    }

    private void assertDiscount(String expected, String cartTotal, int itemCount, String promoCode) {
        BigDecimal total = cartTotal == null ? null : new BigDecimal(cartTotal);
        assertEquals(new BigDecimal(expected), calculator.calculateDiscount(total, itemCount, promoCode));
    }
}
