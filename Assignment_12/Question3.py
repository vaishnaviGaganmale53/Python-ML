# 3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def Arithmetic(num1, num2):
    print("Addition:", num1 + num2)
    print("Subtraction:", num1 - num2)
    print("Multiplication:", num1 * num2)
    if num2 != 0:
        print("Division:", num1 / num2)
    else:
        print("Division: Cannot divide by zero")

def main():
    a, b = map(float, input("Enter two numbers: ").split())
    Arithmetic(a, b)

if __name__ == "__main__":
    main()