#write a program which accept one number from user and return addition of its factors.
#Input: 12    Output: 16

def SumFactors(num):
    total = 0
    for i in range(1, (num // 2) + 1):
        if num % i == 0:
            total = total + i
    return total

def main():
    value = int(input("Enter a number: "))
    result = SumFactors(value)
    print("Addition of factors is:", result)

if __name__ == "__main__":
    main()




#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_4.py
# Enter a number: 12
# Addition of factors is: 16