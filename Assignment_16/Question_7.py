# write a program which contain one function that accept one number from user and return true if number if divisible by 5 otherwise return false.
# Input: 8 → Output: False

# Input: 25 → Output: True

def IsDivisibleBy5(num):
    return num % 5 == 0

def main():
    num = int(input("Enter the number."))
    print(IsDivisibleBy5(num))
    

if  __name__ == "__main__":
    main()



#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_7.py
# Enter the number.8
# False

# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_7.py
# Enter the number.25
# True