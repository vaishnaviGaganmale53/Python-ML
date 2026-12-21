# 4. Write a program which accepts one number and prints reverse of that number.
# Input: 123

# Output: 321


def ReverseNumber(num):
    sign = -1 if num < 0 else 1
    num = abs(num)
    rev = 0
    while num > 0:
        rev = rev * 10 + (num % 10)
        num //= 10
    return sign * rev

def main():
    num = int(input("Enter a number: "))
    print(ReverseNumber(num))

if __name__ == "__main__":
    main()