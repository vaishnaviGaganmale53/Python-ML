#write a program which accepts one number from user and checks whether number is prime or not.

#Input: 5 Output: It is Prime Number

def CheckPrime(num):
    if num <= 1:
        return False
    for i in range(2,int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


def main():
    value = int(input("Enter a number: "))
    if CheckPrime(value):
        print("It is Prime Number")
    else:
        print("It is not Prime Number")

if __name__ == "__main__":
    main()






# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_5.py
# Enter a number: 5
# It is Prime Number

# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_5.py
# Enter a number: 4
# It is not Prime Number