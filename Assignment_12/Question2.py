# 2. Write a program which accepts one number and prints its factors.
# Input: 12

# Output: 1 2 3 4 6 12

def PrintFactors(num):
    if num == 0:
        print("Every non-zero number is a factor of 0")
        return

    num = abs(num)
    for i in range(1, num + 1):
        if num % i == 0:
            print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    PrintFactors(num)

if __name__ == "__main__":
    main()