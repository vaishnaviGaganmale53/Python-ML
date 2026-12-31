#write a program which accept one number and display below pattern 
# Input: 5
# Output:*   *   *   *   *
# *   *   *   *   *
# *   *   *   *   *
# *   *   *   *   *
# *   *   *   *   *


def DisplayPattern(num):
    for i in range(num):
        for j in range(num):
            print("*", end="\t")
        print()

def main():
    value = int(input("Enter a number: "))
    DisplayPattern(value)

if __name__ == "__main__":
    main()










#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_2.py
# Enter a number: 5
# *       *       *       *       *
# *       *       *       *       *
# *       *       *       *       *
# *       *       *       *       *
# *       *       *       *       *