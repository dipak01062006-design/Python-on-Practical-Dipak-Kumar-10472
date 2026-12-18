GST_RATE = 0.18

#Display inventory
def show_inventory(inventory):
    print("\n----- STORE INVENTORY -----")
    for key, item in inventory.items():
        print(key, item)

# Calculate total using recursion
def recursive_total(cart, index=0):
    if index == len(cart):
        return 0

    item = cart[index]
    return item["price"] * item["qty"] + recursive_total(cart, index + 1)

# Calculate tiered discount
def get_discount(amount):
    if amount >= 5000:
        return 0.15
    elif amount >= 3000:
        return 0.10
    elif amount >= 1000:
        return 0.05
    else:
        return 0

# Calculate GST
def calculate_gst(amount):
    return amount * GST_RATE

# Filter available products
def available_products(inventory):
    return list(filter(lambda x: x["stock"] > 0,
                       inventory.values()))

# Calculate discounted price
def final_amount(amount):
    discount = amount * get_discount(amount)
    after_discount = amount - discount
    gst = calculate_gst(after_discount)

    return discount, gst, after_discount + gst
