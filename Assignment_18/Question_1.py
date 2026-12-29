# write a program which accept n number from user and store it into List. Return Addition of all elements from that list.
# Input: Number of elements: 6 | Input Elements: 13 5 45 7 4 56

# Output: 130
def ListOfAddition(Arr):
    total = 0
    for num in Arr:
        total += num
    return total


def main():
    n = int(input("Enter the number of elements: "))
    Arr = []
    for i in range(n):
        Arr.append(int(input(f"Enter the element { i +1 }: ")))
    print(ListOfAddition(Arr))
    


if __name__ == "__main__":
    main()







#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_18>python Question_1.py
# Enter the number of elements: 6
# Enter the element 1: 13
# Enter the element 2: 5
# Enter the element 3: 45
# Enter the element 4: 7
# Enter the element 5: 4
# Enter the element 6: 56
# 130