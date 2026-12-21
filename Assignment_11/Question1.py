#1. Write a program which accepts one number and checks whether it is prime or not.
# Input: 11

# Output: Prime Number


def CheckPrime(num):
    if num <= 1:
        print("Not a Prime Number")
        return

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print("Not a Prime Number")
            return

    print("Prime Number")

def main():
    num = int(input("Enter a number: "))
    CheckPrime(num)

if __name__ == "__main__":
    main()