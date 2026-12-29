#write program which display 10 to 1 on screen..

#output : 10 9 8 7 6 5 4 3 2 1



def DisplayReverse():
    for i in range(10,0,-1):
        print(i,end=" ")
        print()

def main():
    DisplayReverse()

if __name__ == "__main__":
    main()


#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_5.py
# 10
# 9
# 8
# 7
# 6
# 5
# 4
# 3
# 2
# 1