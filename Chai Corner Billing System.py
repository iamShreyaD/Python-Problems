

menu = {"chai": 15, "coffee": 30, "samosa": 20, "sandwich": 50}

# customer's name
name = input("Name: ").title()

# printing menu
for key, value in menu.items():
    print(f"{key}: {value}")

# creating list to store order
order = []

item = input("Item (or done): ").lower().strip()

# until the customer inputs done
while item != "done":
    # if the item is not from menu, then skip that input
    if item not in menu:
        print("Sorry, we don't have that!")
        
    else:
        quantity = input("Quantity: ")
        # figure out how to save the order as tuple and then you can append each tuple to the order list
        if quantity.isdigit() and int(quantity) > 0:
            order.append((item, int(quantity)))
        else:
            print("Enter a valid number above 0: ")
    item = input("Item (or done): ").lower().strip()

print(order)

# input for coupon code
coupon_code = input("Coupon Code: ")

def calculate_total(order):
    # variable for total price
    total = 0
    discount = 0

    # calculate total by value * quantity
    for item, quantity in order:
        total += menu[item] * quantity

    # if coupon code correct and total >= 50, then 10% off of total
    if coupon_code == f"{name.strip()[:3].upper()}10" and total >= 50:
        discount = 0.10 * total

    total = total - discount
    
    return total, discount

print(calculate_total(order))

def receipt(total,discount):
    print(f"--- Receipt for {name.title()}")
    for item, quantity in order:
        print(f"{item} x {quantity} = ₹{menu[item]*quantity}")
    print(f"Different items: {len({item for item, quantity in order})}")
    print(f"Total: {total+discount}")
    # figure out how to access the local discount variable outside the function
    print(f"Discount: ₹{discount}")
    print(f"To pay: ₹{total}")

total, discount = calculate_total(order)

receipt(total, discount)


    
  