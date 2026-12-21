# 2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.
# Input: 10 20

# Output: 20 is greater

def ChkGreater(num1, num2):
    if num1 > num2:
        print(f"{num1} is greater")
    elif num2 > num1:
        print(f"{num2} is greater")
    else:
        print("Both numbers are equal")

def main():
    a, b = map(int, input("Enter two numbers: ").split())
    ChkGreater(a, b)

if __name__ == "__main__":
    main()