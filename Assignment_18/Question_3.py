#write a program which accept N number from user and store it into List Return minimum number from that list.
#Input: Number of elements: 4 | Input Elements: 13 5 45 7
# output : 5

# same as previous question

def MinNumFromList(arr):               
    minimum = arr[0]                    # # consider list base/starting value hi saglyat mothi aahe asa         
    for num in arr[1:]:        # loop for remaing elements --> first element already consider kela aahe 
        if num < minimum:     # aata cha num ha ata paryantchya maximum peksha motha asel tar..
            minimum = num
    return minimum  #complite list check karun last cha sarvat lahan number return  karne...

def main():
    n = int(input("Enter the number of element :")) 
    arr = []                               # empty list
    for i in range(n):                  # 0 to n - 1 paryat loop
        arr.append(int(input(f"Enter the element { i + 1}: ")))   # f""  --> Formatted String Literal ---> by using thid string chya aat variables, calculations, function call chi valu taku sakto....
        
           # {i = 1} ----->  here i start from 0 . user la Enter element 0  :  asa na yeta Enter element 1:,Enter element 2:.. asa show hoil
    print(MinNumFromList(arr))              #call 

if __name__ == "__main__":
    main()




# C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_18>python Question_3.py
# Enter the number of element :4
# Enter the element 1: 13
# Enter the element 2: 5
# Enter the element 3: 45
# Enter the element 4: 7
# 5


