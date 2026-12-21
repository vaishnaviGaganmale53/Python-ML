# 2. Write a program which accepts one number and prints count of digits in that number.
# Input: 7521

# Output: 4

def CountDigits(num):
    num = abs(num)
    if num == 0:
        return 1

    count = 0
    while num > 0:
        count += 1
        num //= 10
    return count

def main():
    num = int(input("Enter a number: "))
    print(CountDigits(num))

if __name__ == "__main__":
    main()