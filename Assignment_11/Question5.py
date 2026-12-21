# 5. Write a program which accepts one number and checks whether it is palindrome or not.
# Input: 121

# Output: Palindrome

def CheckPalindrome(num):
    if num < 0:
        print("Not a Palindrome")
        return

    original = num
    rev = 0
    while num > 0:
        rev = rev * 10 + (num % 10)
        num //= 10

    if original == rev:
        print("Palindrome")
    else:
        print("Not a Palindrome")

def main():
    num = int(input("Enter a number: "))
    CheckPalindrome(num)

if __name__ == "__main__":
    main()
