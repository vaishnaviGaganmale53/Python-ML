# write a program which accept number from user and store it into List . return maximum number from that List.

# Input: Number of elements: 7 | Input Elements: 13 5 45 7 4 56 34

# Output: 56
def MaxNumFromList(arr):               
    maximum = arr[0]                    # # consider list base/starting value hi saglyat mothi aahe asa         
    for num in arr[1:]:        # loop for remaing elements --> first element already consider kela aahe 
        if num > maximum:     # aata cha num ha ata paryantchya maximum peksha motha asel tar..
            maximum = num
    return maximum  #complite list check karun last cha sarvat motha number return  karne...

def main():
    n = int(input("Enter the number of element :")) 
    arr = []                               # empty list
    for i in range(n):                  # 0 to n - 1 paryat loop
        arr.append(int(input(f"Enter the element { i + 1}: ")))   # f""  --> Formatted String Literal ---> by using thid string chya aat variables, calculations, function call chi valu taku sakto....
        
           # {i = 1} ----->  here i start from 0 . user la Enter element 0  :  asa na yeta Enter element 1:,Enter element 2:.. asa show hoil
    print(MaxNumFromList(arr))              #call 

if __name__ == "__main__":
    main()




#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_18>python Question_2.py
# Enter the number of element :7
# Enter the element 1: 13
# Enter the element 2: 5
# Enter the element 3: 45
# Enter the element 4: 7
# Enter the element 5: 4
# Enter the element 6: 56
# Enter the element 7: 34
# 56