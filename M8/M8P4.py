total = 0
count = 0

file = open("orders.txt", "r")

for line in file:
    item = line.strip()
    quantity = int(file.readline())
    price = float(file.readline())

    extended_price = quantity * price
    total = total + extended_price
    count = count + 1

    print(f"Item: {item}")
    print(f"Quantity: {quantity}")
    print(f"Price: ${price:,.2f}")
    print(f"Extended price: ${extended_price:,.2f}")
    print()

file.close()

average = total / count

print(f"Sum of extended prices: ${total:,.2f}")
print(f"Number of orders: {count}")
print(f"Average order: ${average:,.2f}")
