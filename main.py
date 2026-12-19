def greet_customer():
    print("Welcome to the lemonade stand!")
    print("Fresh lemonade made just for you!")

greet_customer()

price_per_cup = float(input("Enter the price per cup in dollars: "))
num_of_cups_sold = int(input("Enter the number of cups sold: "))

def calculate_total(price,cups):
    total = price*cups
    return total
total_cost = calculate_total(price_per_cup, num_of_cups_sold)
rounded_total = round(total_cost, 2)
print(f"The total cost is {rounded_total}")

amount_paid = float(input("Enter the amount paid by the customer: "))

def calculate_change(total, paid):
    change = paid - total
    return change
money_back = calculate_change(rounded_total, amount_paid)
rounded_change = round(money_back, 2)
print(f"The change is {rounded_change}")

def thank_you(cups):
    if cups >= 5:
        return  "Wow, Big order! Thank you for your support"
    else:
        return "Thanks for stopping by my stand."

thanks = thank_you(num_of_cups_sold)
print("===========================================")
print(f"Price per cup is {price_per_cup}")
print(f"Cups sold is {num_of_cups_sold}")
print(f"Total cost is {rounded_total}")
print(f"Amount paid is {amount_paid}")
print(f"Change due is {rounded_change}")
print(thanks)
print("===========================================")