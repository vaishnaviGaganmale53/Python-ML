# 2. Write a program which accepts radius of circle and prints area of circle.

PI = 3.141592653589793

def CircleArea(radius):
    return PI * radius * radius

def main():
    radius = float(input("Enter radius: "))
    print("Area of circle:", CircleArea(radius))

if __name__ == "__main__":
    main()