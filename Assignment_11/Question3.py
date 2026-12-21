# 3. Write a program which accepts one number and prints sum of digits.
# Input: 123

# Output: 6

def SumDigits(num):
    num = abs(num)
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    return total

def main():
    num = int(input("Enter a number: "))
    print(SumDigits(num))

if __name__ == "__main__":
    main()