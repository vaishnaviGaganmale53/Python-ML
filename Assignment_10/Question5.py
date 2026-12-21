# 5. Write a program which accepts one number and prints all odd numbers till that number.

def PrintOdd(num):
    for i in range(1, num + 1, 2):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    PrintOdd(num)

if __name__ == "__main__":
    main()
