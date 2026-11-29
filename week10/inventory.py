# Reflection
# 1. I was surprised that a negative index counts backward from the end of a
#    list. I can use inventory[-1] to get the last item even when I add or remove
#    items and the length changes.
#
# 2. When I was working with several letters that needed to be sent, I could
#    have kept the pending letters in a Python list. I could remove each letter
#    as I sent it and use len() to see how many were left, which would have saved
#    me from manually counting rows in Excel.

# Exercise 1: Build the list
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))

# Exercise 2: Index practice
middle_index = len(inventory) // 2
print(inventory[0])
print(inventory[-1])
print(inventory[middle_index])

# Exercise 3: Slicing
print(inventory[:3])
print(inventory[-2:])
print(inventory[::2])

# Exercise 4: Modify
inventory.append("envelope")
print(inventory)
inventory.remove("tape")
print(inventory)
inventory.sort()
print(inventory)

# Exercise 5: Tuple comparison
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError:
    print("TypeError caught. Tuples keep coordinates fixed after creation.")
print(coords)

# Exercise 6: Average of a list of sales
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
average = total / count
print(f"Total: {total}")
print(f"Count: {count}")
print(f"Average: {average}")
print(f"Best: {max(sales)}")
print(f"Worst: {min(sales)}")

# Exercise 7: Accumulator pattern
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.90, 2))
print(prices)
print(discounted)

# Exercise 8: Filter above threshold
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for day_sales in sales:
    if day_sales > 300:
        high_sales.append(day_sales)

high_sales_count = len(high_sales)
high_sales_average = sum(high_sales) / high_sales_count
print(high_sales)
print(f"Count: {high_sales_count}")
print(f"Avg: {high_sales_average:.2f}")
