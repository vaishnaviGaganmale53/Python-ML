#write a program which accept one number from user and display below pattern.

# Input: 5
# Output:
# 1
# 1   2
# 1   2   3
# 1   2   3   4
# 1   2   3   4   5


def DisplayPattern(num):
    for i in range(1, num + 1):
        for j in range(1, i + 1):
            print(j, end="\t")
        print()
def main():
    Value = int(input("Enter a number :"))
    DisplayPattern(Value)

if __name__ == "__main__":
    main()






#     C:\Users\gagan\OneDrive\Desktop\Python-ML\Assignment_17>python Question_8.py
# Enter a number :5
# 1
# 1       2
# 1       2       3
# 1       2       3       4
# 1       2       3       4       5
