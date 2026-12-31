# write a program which accept number from user and return addition of digits in that number.

#Input: 5187934 Output: 37

def SumDigits(num):
    num = abs(num)
    total = 0
    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10
    return total

def main():
    value = int(input("Enter a number: "))
    result = SumDigits(value)
    print("Addition of digits:", result)

if __name__ == "__main__":
    main()



#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_10.py
# Enter a number: 5187934
# Addition of digits: 37

# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_10.py
# Enter a number: 12342256
# Addition of digits: 25