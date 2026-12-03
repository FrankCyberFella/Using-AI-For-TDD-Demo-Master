namespace TddDemo;

/// <summary>Exercise 1 in BUSINESS_RULES.md.</summary>
public class DiscountCalculator
{
    private const decimal MidTierMinimum = 50.00m;
    private const decimal TopTierMinimum = 100.00m;
    private const decimal MidTierRate = 0.05m;
    private const decimal TopTierRate = 0.10m;
    private const string PromoCode = "SAVE10";
    private const decimal PromoMinimum = 20.00m;
    private const decimal PromoAmount = 10.00m;
    private const int CurrencyDecimals = 2;

    // The rules also cap the discount at the cart total. No valid input can exceed it, so no test
    // can drive that code and it is left out.
    public decimal CalculateDiscount(decimal? cartTotal, int itemCount, string? promoCode)
    {
        if (cartTotal is not > 0 || itemCount <= 0)
        {
            return 0.00m;
        }

        var total = cartTotal.Value;
        return Math.Round(
            VolumeDiscount(total) + PromoDiscount(total, promoCode),
            CurrencyDecimals,
            MidpointRounding.AwayFromZero);
    }

    private static decimal VolumeDiscount(decimal cartTotal) => cartTotal switch
    {
        >= TopTierMinimum => cartTotal * TopTierRate,
        >= MidTierMinimum => cartTotal * MidTierRate,
        _ => 0m,
    };

    private static decimal PromoDiscount(decimal cartTotal, string? promoCode)
    {
        var applies = string.Equals(promoCode?.Trim(), PromoCode, StringComparison.OrdinalIgnoreCase)
            && cartTotal >= PromoMinimum;
        return applies ? PromoAmount : 0m;
    }
}
