# 3. Write a program which accepts one number and prints square of that number.
# Input: 5

# Output: 25

def Square(num):
    return num * num

def main():
    num = int(input("Enter a number: "))
    print(Square(num))

if __name__ == "__main__":
    main()