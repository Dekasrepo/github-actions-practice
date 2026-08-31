# app.py

def add(a, b, c):
    return a + b + c

def subtract(a, b):
    return a - b

def main():
    print("--- Simple Calculator ---")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return

    print("\n--- Results ---")
    print(f"{num1} + {num2} = {add(num1, num2)}")
    print(f"{num1} - {num2} = {subtract(num1, num2)}")

if __name__ == "__main__":
    main()
