# write a program which accept number from user and store it into List. Accept one another number form user and return frequency of that number from List...

# Input: Number of elements: 11 | Input Elements: 13 5 45 7 4 56 5 34 2 5 65 | Element to search:    5
def Frequency(num, target):
    count = 0
    for i in num:
        if i == target:
            count += 1
    return count


def main():
    n = int(input("Enter the number of Eement :"))
    num = []
    for i in range(n):
        num.append(int(input(f"Enter element {i  + 1}: ")))                 # i.append  ----> here i try to use i = integer  ===> but .append() hi only list chi method aahe...
    target = int(input("Element which you want to search :"))

    print(Frequency(num, target))
if __name__ == "__main__":
    main()




# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_18>python Question_4.py
# Enter the number of Eement :11
# Enter element 1: 13
# Enter element 2: 5
# Enter element 3: 45
# Enter element 4: 7
# Enter element 5: 4
# Enter element 6: 56
# Enter element 7: 5
# Enter element 8: 34
# Enter element 9: 2
# Enter element 10: 5
# Enter element 11: 65
# Element which you want to search :5
# 3