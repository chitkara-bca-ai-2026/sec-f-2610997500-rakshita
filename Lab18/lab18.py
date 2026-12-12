# Lab 18 - Mathematics Learning Tool

# Recursive function for factorial
def factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)


# Recursive function for Fibonacci
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Main menu
while True:
    print("\n==============================")
    print("    MATHEMATICS LEARNING TOOL")
    print("==============================")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")

    choice = int(input("Enter choice (1-3): "))

    if choice == 1:
        n = int(input("Enter a non-negative integer: "))

        if n < 0:
            print("Please enter a non-negative number.")
        else:
            print("[RESULT] Factorial of", n, "is:", factorial(n))

    elif choice == 2:
        terms = int(input("Enter number of terms to generate: "))

        if terms < 0:
            print("Please enter a non-negative number.")
        else:
            series = []
            for i in range(terms):
                series.append(fibonacci(i))

            print("[RESULT] Fibonacci series (", terms, "terms):", series)

    elif choice == 3:
        print("Thank you for using the Mathematics Learning Tool. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")