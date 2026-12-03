# Domain Specifications & Business Rules

This document defines the exact functional contracts for the workshop exercises. Any implementation or test assertion must strictly adhere to these specifications.

---

## Exercise 1: E-Commerce Discount Calculator (`DiscountCalculator`)

* **Signature:** `CalculateDiscount(cartTotal, itemCount, promoCode) -> decimal`
* **Tiered Volume Discounts (based on `cartTotal`):**
  * `cartTotal < $50.00`: **0%** discount
  * `$50.00 <= cartTotal < $100.00`: **5%** discount
  * `cartTotal >= $100.00`: **10%** discount
* **Promotional Code (`promoCode`):**
  * Code `"SAVE10"` (case-insensitive, trimmed) adds a flat **$10.00** discount **only if** `cartTotal >= $20.00`.
  * Invalid, null, empty, or whitespace promo codes apply **$0.00** additional discount.
* **Boundary & Guard Rules:**
  * If `cartTotal <= 0` or `itemCount <= 0`, return **$0.00** (or throw an invalid argument error if explicitly specified by the contract).
  * Total calculated discount must never exceed `cartTotal` (cap discount at `cartTotal`).
  * Round all currency outputs to 2 decimal places (`MidpointRounding.AwayFromZero` / `HALF_UP`).

---

## Exercise 2: Password Policy Validator (`PasswordValidator`)

* **Signature:** `Validate(password) -> boolean`
* **Validation Criteria (all must pass to return `true`):**
  1. **Non-Empty:** Must not be `null`, empty, or whitespace-only.
  2. **Minimum Length:** Must be at least **8 characters** long.
  3. **Uppercase Requirement:** Must contain at least **1 uppercase letter** (`A–Z`).
  4. **Digit Requirement:** Must contain at least **1 numeric digit** (`0–9`).
  5. **No Sequential Digits:** Must **not** contain 3 or more consecutive ascending or descending digits (e.g., `"123"`, `"456"`, `"789"`, `"321"` are forbidden).

---

## Exercise 3: Order Processor (`OrderProcessor`)

* **Signature:** `ProcessOrder(amount, state, isMember, loyaltyYears) -> OrderResult`
* **Input Validation:**
  * If `amount <= 0` (or `null`), fail immediately with `IsSuccess = false`, `FinalAmount = 0.00`, `Message = "Invalid Amount"`.
  * Supported states are strictly `"OH"`, `"AZ"`, and `"TX"`. Any other state fails with `IsSuccess = false`, `FinalAmount = 0.00`, `Message = "Unsupported State"`.
* **State Tax Rates (applied to base `amount`):**
  * `"OH"`: **5.75%** (`0.0575`)
  * `"AZ"`: **5.60%** (`0.056`)
  * `"TX"`: **6.25%** (`0.0625`)
* **Member Loyalty Discounts (applied to base `amount`, only if `isMember == true`):**
  * `loyaltyYears >= 5`: **15%** (`0.15`)
  * `2 <= loyaltyYears < 5`: **5%** (`0.05`)
  * `loyaltyYears < 2`: **2%** (`0.02`)
  * Non-members (`isMember == false`): **0%**
* **Final Calculation:**
  * `FinalAmount = max(0.00, round(amount + tax - discount, 2))`
  * Return `IsSuccess = true`, `Message = "Processed"`.
