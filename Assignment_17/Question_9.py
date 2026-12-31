##write a program which accept one number from user and returns number of digits in that number.
# Input: 5187934    
# Output: 7
#  

def CountDigits(num):
    num = abs(num)
    if num == 0:
        return 1
    count = 0
    while num > 0:
        count = count + 1
        num = num // 10
    return count

def main():
    value = int(input("Enter a number: "))
    result = CountDigits(value)
    print("Number of digits:", result)

if __name__ == "__main__":
    main()




#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_9.py
# Enter a number: 5187934
# Number of digits: 7

# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_9.py
# Enter a number: 23456754
# Number of digits: 8