# create one module named as Arithmetic which contains 4 functions as Add() for addition, sub() for substraction, mult() for multiplication and dive() for Division. all function accept two parameter as number  and perform the operation. write a python program which  calls all the fuctions from Arithmetic modeule by Accepting the parameters from users. 



import Arithmetic

def main():
    value1 = float(input("Enter first number: "))
    value2 = float(input("Enter second number: "))

    print("Addition:", Arithmetic.Add(value1, value2))
    print("Subtraction:", Arithmetic.Sub(value1, value2))
    print("Multiplication:", Arithmetic.Mult(value1, value2))
    print("Division:", Arithmetic.Div(value1, value2))

if __name__ == "__main__":
    main()







#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_1.py
# Enter first number: 4
# Enter second number: 34
# Addition: 38.0
# Subtraction: -30.0
# Multiplication: 136.0
# Division: 0.11764705882352941