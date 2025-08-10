binary = input("Enter a binary number: ")
try:
    decimal = int(binary, 2)
    print("Decimal equivalent:", decimal)
except ValueError:
    print("Invalid input. Please enter a binary number using only 0 and 1.")
