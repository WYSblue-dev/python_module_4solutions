# robust_calc.py — Handles bad input gracefully

print("=" * 30)
print("    Tip Calculator")
print("=" * 30)

# Get bill amount with error handling
# Even more robust version
try:
    bill = float(input("\nEnter the bill amount: $"))
    if bill < 0:
        print("Error: Bill amount can't be negative.")
        exit()
    if bill == 0:
        print("Nothing to tip on!")
        exit()
except ValueError:
    print("Error: Please enter a valid number.")
    exit()

try:
    tip_rate = float(input("Enter tip percentage (e.g., 20): "))
    if tip_rate < 0:
        print("Error: Tip percentage can't be negative.")
        exit()
    if tip_rate > 100:
        print(f"Wow, {tip_rate:.0f}% is very generous!")
        # Not an error — just a comment. Program continues.
except ValueError:
    print("Error: Please enter a valid number.")
    exit()
    bill = float(input("\nEnter the bill amount: $"))

# Calculate (safe because we know both are numbers now)
tip = bill * (tip_rate / 100)
total = bill + tip

# Display
print(f"\nBill:  ${bill:.2f}")
print(f"Tip ({tip_rate:.0f}%): ${tip:.2f}")
print(f"Total: ${total:.2f}")
