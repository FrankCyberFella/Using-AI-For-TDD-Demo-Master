using System.Globalization;

namespace TddDemo.Tests;

public class DiscountCalculatorTests
{
    private readonly DiscountCalculator _calculator = new();

    [Theory]
    [InlineData("49.99", "0.00")]
    [InlineData("50.00", "2.50")]
    [InlineData("99.99", "5.00")]
    [InlineData("100.00", "10.00")]
    [InlineData("150.00", "15.00")]
    public void VolumeDiscountTiers(string cartTotal, string expected) =>
        AssertDiscount(expected, cartTotal, 1, null);

    [Fact]
    public void HalfACentRoundsUp() => AssertDiscount("2.51", "50.10", 1, null);

    [Theory]
    [InlineData("19.99", "SAVE10", "0.00")]
    [InlineData("20.00", "SAVE10", "10.00")]
    [InlineData("5.00", "SAVE10", "0.00")]
    [InlineData("100.00", "  save10  ", "20.00")]
    public void Save10NeedsTwentyDollarsAndIgnoresCaseAndSpaces(string cartTotal, string promoCode, string expected) =>
        AssertDiscount(expected, cartTotal, 1, promoCode);

    [Theory]
    [InlineData(null)]
    [InlineData("")]
    [InlineData("   ")]
    [InlineData("SAVE20")]
    public void MissingBlankOrUnknownCodeAddsNothing(string? promoCode) =>
        AssertDiscount("10.00", "100.00", 1, promoCode);

    [Theory]
    [InlineData("0.00", 1)]
    [InlineData("-100.00", 1)]
    [InlineData("100.00", 0)]
    [InlineData("100.00", -1)]
    [InlineData(null, 1)]
    public void NoDiscountForInvalidInput(string? cartTotal, int itemCount) =>
        AssertDiscount("0.00", cartTotal, itemCount, "SAVE10");

    // Attributes cannot hold decimal values, so examples are written as text.
    private void AssertDiscount(string expected, string? cartTotal, int itemCount, string? promoCode)
    {
        decimal? total = cartTotal is null ? null : Parse(cartTotal);
        Assert.Equal(Parse(expected), _calculator.CalculateDiscount(total, itemCount, promoCode));
    }

    private static decimal Parse(string value) => decimal.Parse(value, CultureInfo.InvariantCulture);
}
