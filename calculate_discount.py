def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Args:
        price (float): The original price
        discount_percent (float): The discount percentage
    
    Returns:
        float: The final price after discount (if applicable)
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price


# Example usage
if __name__ == "__main__":
    # Test cases
    print(f"Price: $100, Discount: 25% -> Final: ${calculate_discount(100, 25)}")
    print(f"Price: $100, Discount: 15% -> Final: ${calculate_discount(100, 15)}")
    print(f"Price: $50, Discount: 20% -> Final: ${calculate_discount(50, 20)}")