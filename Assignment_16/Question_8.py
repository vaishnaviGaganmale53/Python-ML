# write a program which accept number from user  and print that number of * on screen ..

# input : 5
# Output : * * * * *

def PrintStars(num):
    for _ in range(num):
        print("*", end=" ")
    print()

def main():
    num = int(input("Enter a number: "))
    PrintStars(num)

if __name__ == "__main__":
    main()


#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_16>python Question_8.py
# Enter a number: 5
# * * * * *