# --- Self-Assessment Questions ---

# 1. The first one was about the no plus sign in front of the equals sign. I found it from the first traceback. It shows that I need to be more careful and look better when checking my code.

# 2. It applies a specific discount to a product based on it's tier. I personally believe they could for sure.

# 3. Yes it definetely helped my understanding.

# --- Ai Disclosure ---
# I used Gemini to help me figure out the errors in my code in Exercise 5.

# --- Exercise 1 ---

# Defining a function
def calculate_tax(price, rate):
    return price * rate\

# Calling the function

tax1 = calculate_tax(100, 0.07)
tax2 = calculate_tax(250, 0.08)

print(f"Tax for $100 at 7%: ${tax1:.2f}")
print(f"Tax for $250 at 8%: ${tax2:.2f}")
print(f"Tax for $350 at 5%: ${calculate_tax(350, 0.05):.2f}")

# --- Exercise 2 ---

# Defining a function with multiple parameters
def apply_discount(price, tier):
    if tier == "gold":
        return price * 0.85
    elif tier == "silver":
        return price * 0.90
    elif tier == "bronze":
        return price * 0.95
    else:
        return price

# Calling the function with different tiers
original_price = 200

for tier in ["gold", "silver", "bronze", "none"]:
    print(f"{tier}: ${apply_discount(original_price, tier):.2f}")

# --- Exercise 3 ---

def final_price(price, tax_rate, discount_tier):
    discounted_price = apply_discount(price, discount_tier)
    tax = calculate_tax(discounted_price, tax_rate)
    return discounted_price + tax

# Calling the final_price function
print(f"final_price(200, 0.07, 'gold') = ${final_price(200, 0.07, 'gold'):.2f}")

# --- Exercise 4 ---

orders = [(200, 'gold'), (150, 'silver'), (80, 'bronze'), (500, 'none')]

for price, tier in orders:
    total = final_price(price, 0.07, tier)
    print(f"Price: ${price} | Tier: {tier} | Total: ${total:.2f}")

# --- Exercise 6 ---

x = 100 # global x

def double_it():
    x = 999 # local x
    return x * 2

print(x)    
print(double_it())
print(x)

# --- Exercise 5 ---

sales = [120, 80, 250, 175, 90]

total = 0
for sale in sales:
    total += sale  
print(f"Total: ${total}")

count = 0
for sale in sales: 
    count += 1
print(f"Count: {count}")

i = 0
while i < len(sales):  
    print(sales[i])
    i += 1

# 1. For the first one I put a plus sign in front of the equals sign to fix the code.
# 2. For the second one I added a colon after the word sales to fix the code.
# 3. For the third one I took away the equals sign to fix the code.
