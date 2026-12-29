#5. Write a program which accept N numbers from user and store it into List. Return addition of all prime numbers from that List. Main python file accepts N numbers from user and pass each number to ChkPrime() function which is part of our user defined module named as MarvellousNum. Name of the function from main python file should be ListPrime().   

# Input: Number of elements: 11 | Input Elements: 13 5 45 7 4 56 10 34 2 5 8   Output: 54 (13 + 5 + 7 + 2 + 5)


# hi main file aahe       -->  (MarvellousNum.py) import keli aahe...from  Assign_18Question_5.py file .


import MarvellousNum

def ListPrime(arr):
    prime_sum = 0
    for num in arr:
        if MarvellousNum.ChkPrime(num):
            prime_sum += num
    return prime_sum

def main():
    n = int(input("Enter number of elements: "))
    arr = []
    for i in range(n):
        arr.append(int(input(f"Enter the element {i + 1}: ")))
    print(ListPrime(arr))

if __name__ == "__main__":
    main()


# in question ---> Output: 54  is wrong ----> myt be printing mistake 



#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_18>python Assign_18Question_5.py
# Enter number of elements: 11
# Enter the element 1: 13
# Enter the element 2: 5
# Enter the element 3: 45
# Enter the element 4: 7
# Enter the element 5: 4
# Enter the element 6: 56
# Enter the element 7: 10
# Enter the element 8: 34
# Enter the element 9: 2
# Enter the element 10: 5
# Enter the element 11: 8
# 32
