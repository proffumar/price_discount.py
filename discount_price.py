def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        # calculate and apply discount
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        # no discount applied
        return price

# Prompting the  user for input
price = float(input("Enter the original price of your item: "))
discount_percent = float(input("Enter the discount percentage: "))

# Call the function
final_price = calculate_discount(price, discount_percent)

# Print the result
print("Final price after discount:", final_price)
