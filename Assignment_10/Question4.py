# 4. Write a program which accepts one number and prints all even numbers till that number.
# Input: 10

# Output: 2 4 6 8 10


def PrintEven(num):
    for i in range(2, num + 1, 2):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    PrintEven(num)

if __name__ == "__main__":
    main()