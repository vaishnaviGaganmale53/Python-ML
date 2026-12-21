# 3. Write a program which accepts one number and checks whether it is perfect number or not.
# Input: 6

# Output: Perfect Number

def CheckPerfect(num):
    if num <= 1:
        print("Not a Perfect Number")
        return

    divisor_sum = 0
    for i in range(1, num):
        if num % i == 0:
            divisor_sum += i

    if divisor_sum == num:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

def main():
    num = int(input("Enter a number: "))
    CheckPerfect(num)

if __name__ == "__main__":
    main()