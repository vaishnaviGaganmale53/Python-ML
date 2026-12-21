# 4. Write a program which accepts one number and prints that many numbers starting from 1.
# Input: 5

# Output: 1 2 3 4 5

def PrintNumbers(num):
    for i in range(1, num + 1):
        print(i, end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    PrintNumbers(num)

if __name__ == "__main__":
    main()