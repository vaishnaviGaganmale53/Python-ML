# write a program which accept number from user and check whether that number is positive or nagative or zero...

# Input: 11 → Output: Positive Number

# Input: -8 → Output: Negative Number

# Input: 0 → Output: Zero

def IdentifyNumber(num):
    if num > 0:
        print("Number is Positive..")
    elif num < 0:
        print("Number is negative..")
    else:
        print("Number is zero")

def main():
    num  = int(input("Enter a number :"))
    IdentifyNumber(num)


if __name__ == "__main__":
    main()



# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_6.py
# Enter a number :11
# Number is Positive..

# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_6.py
# Enter a number :8
# Number is Positive..

# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_6.py
# Enter a number :0
# Number is zero