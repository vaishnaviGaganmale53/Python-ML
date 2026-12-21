# 1. Write a program which accepts length and width of rectangle and prints area.


def RectangleArea(length, width):
    return length * width

def main():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    print("Area of rectangle:", RectangleArea(length, width))

if __name__ == "__main__":
    main()