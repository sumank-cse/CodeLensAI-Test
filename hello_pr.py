"""Simple order discount helper for a quick PR test."""


def calculate_final_price(price: float, discount_percent: float = 0.0) -> float:
    """Return the final price after applying a percentage discount."""
    if price < 0:
        raise ValueError("Price cannot be negative.")
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount percent must be between 0 and 100.")

    discount_amount = price * (discount_percent / 100.0)
    return round(price - discount_amount, 2)


def main() -> None:
    original_price = 1499.0
    discount = 15.0
    final_price = calculate_final_price(original_price, discount)
    print(f"Original: ₹{original_price:.2f} | Final: ₹{final_price:.2f}")


if __name__ == "__main__":
    main()
