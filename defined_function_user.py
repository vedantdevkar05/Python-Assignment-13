def AreaRectangle(length, width):
    result = 0
    result = length * width
    return result

def main():
    val1 = float(input("Enter length : "))
    val2 = float(input("Enter width : "))

    ans = AreaRectangle(val1, val2)
    print("Area of rectangle is :", ans)

if __name__ == "__main__":
    main()
