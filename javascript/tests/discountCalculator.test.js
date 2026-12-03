import assert from "node:assert/strict";
import { describe, test } from "node:test";

import { DiscountCalculator } from "../src/discountCalculator.js";

describe("DiscountCalculator", () => {
  const calculator = new DiscountCalculator();

  function check(name, cartTotal, itemCount, promoCode, expected) {
    test(`${name}: cart ${cartTotal}, items ${itemCount}, code [${promoCode}] gets ${expected}`, () => {
      assert.equal(calculator.calculateDiscount(cartTotal, itemCount, promoCode), expected);
    });
  }

  for (const [total, expected] of [[49.99, 0], [50, 2.5], [99.99, 5], [100, 10], [150, 15]]) {
    check("volume tiers", total, 1, null, expected);
  }

  check("half a cent rounds up", 50.1, 1, null, 2.51);

  for (const [total, code, expected] of [
    [19.99, "SAVE10", 0],
    [20, "SAVE10", 10],
    [5, "SAVE10", 0],
    [100, "  save10  ", 20],
  ]) {
    check("SAVE10 needs $20 and ignores case and spaces", total, 1, code, expected);
  }

  for (const code of [null, "", "   ", "SAVE20"]) {
    check("other codes add nothing", 100, 1, code, 10);
  }

  for (const [total, items] of [[0, 1], [-100, 1], [100, 0], [100, -1], [null, 1]]) {
    check("no discount for invalid input", total, items, "SAVE10", 0);
  }
});
