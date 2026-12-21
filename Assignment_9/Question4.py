# 4. Write a program which accepts one number and prints cube of that number.

def Cube(num):
    return num * num * num

def main():
    num = int(input("Enter a number: "))
    print(Cube(num))

if __name__ == "__main__":
    main()