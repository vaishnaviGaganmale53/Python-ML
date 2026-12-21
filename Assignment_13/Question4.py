# 4. Write a program which accepts one number and prints binary equivalent.

def PrintBinary(num):
    if num == 0:
        print("0")
        return

    sign = "-" if num < 0 else ""
    n = abs(num)
    bits = []
    while n > 0:
        bits.append(str(n % 2))
        n //= 2
    print(sign + "".join(reversed(bits)))

def main():
    num = int(input("Enter a number: "))
    PrintBinary(num)

if __name__ == "__main__":
    main()