# Write a program which contain one function named as Add() which accept two numbers from user and return addition of that two numbers..

#input:  11 5
#Output: 16

def Add(num1, num2):
    return num1 + num2


def main():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the secand number: "))
    print(Add(num1, num2))

if __name__ == "__main__":
    main()



# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_3.py
# Enter the first number: 11
# Enter the secand number: 5
# 16