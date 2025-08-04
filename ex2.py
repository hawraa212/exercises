# Ask the user to enter a number
num = int(input("Enter a number: "))

# Check if the number is even or odd, and if it's a multiple of 4
if num % 4 == 0:
    print(f"The number {num} is divisible by 4 (and even).")
elif num % 2 == 0:
    print(f"The number {num} is even.")
else:
    print(f"The number {num} is odd.")

# Ask for another number to divide the first number by
check = int(input("Enter a number to divide by: "))

# Check if the first number divides evenly by the second
if num % check == 0:
    print(f"{num} divides evenly by {check}.")
else:
    print(f"{num} does not divide evenly by {check}.")
