const CENTS_PER_DOLLAR = 100;
const MID_TIER_MINIMUM_CENTS = 5000;
const TOP_TIER_MINIMUM_CENTS = 10000;
const MID_TIER_PERCENT = 5;
const TOP_TIER_PERCENT = 10;
const PROMO_CODE = "SAVE10";
const PROMO_MINIMUM_CENTS = 2000;
const PROMO_AMOUNT_CENTS = 1000;

/** Exercise 1 in BUSINESS_RULES.md. */
export class DiscountCalculator {
  // The rules also cap the discount at the cart total. No valid input can exceed it, so no test
  // can drive that code and it is left out.
  calculateDiscount(cartTotal, itemCount, promoCode) {
    if (cartTotal === null || cartTotal <= 0 || itemCount <= 0) {
      return 0;
    }
    const totalCents = Math.round(cartTotal * CENTS_PER_DOLLAR);
    const discountCents =
      this.#volumeDiscountCents(totalCents) + this.#promoDiscountCents(totalCents, promoCode);
    return discountCents / CENTS_PER_DOLLAR;
  }

  #volumeDiscountCents(totalCents) {
    let percent = 0;
    if (totalCents >= TOP_TIER_MINIMUM_CENTS) {
      percent = TOP_TIER_PERCENT;
    } else if (totalCents >= MID_TIER_MINIMUM_CENTS) {
      percent = MID_TIER_PERCENT;
    }
    // Math.round rounds halves up for the non-negative amounts that reach this point.
    return Math.round((totalCents * percent) / 100);
  }

  #promoDiscountCents(totalCents, promoCode) {
    const applies =
      promoCode?.trim().toUpperCase() === PROMO_CODE && totalCents >= PROMO_MINIMUM_CENTS;
    return applies ? PROMO_AMOUNT_CENTS : 0;
  }
}
