# write a program which accept one number from user and return its factorial.
#Input: 5    Output: 120

def Factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
    return fact

def main():
    value = int(input("Enter a number: "))
    result = Factorial(value)
    print("Factorial is:", result)

if __name__ == "__main__":
    main()




    
# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_3.py
# Enter a number: 5
# Factorial is: 120
