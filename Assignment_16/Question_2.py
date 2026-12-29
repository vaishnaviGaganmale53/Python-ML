# 2. Write a program which contains one function named as ChkNum() which accept one parameter as number. If number is even then it should display "Even number" otherwise display "Odd number" on console
# Input: 11 → Output: Odd Number

# Input: 8 → Output: Even Number

def checkNum(num):
    if num % 2 ==0:
        print("Number is even..")
    else:
        print("number is Odd..")

def main():
    num = int(input("Enter the number:"))
    checkNum(num)

if __name__ == "__main__":
    main()





# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_2.py
# Enter the number:3
# number is Odd..

# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_2.py
# Enter the number:11
# number is Odd..

# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_2.py
# Enter the number:8
# Number is even..