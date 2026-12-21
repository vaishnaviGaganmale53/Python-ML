# 3. Write a program which accepts one number and prints factorial of that number.
# Input: 5

# Output: 120

def Factorial(num):
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result

def main():
    num = int(input("Enter a number: "))
    print(Factorial(num))

if __name__ == "__main__":
    main()