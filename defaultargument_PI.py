def AreaCircle(radius, PI = 3.14):
    result = 0
    result = PI * radius * radius
    return result

def main():
    val = float(input("Enter radius : "))

    ans = AreaCircle(val)
    print("Area of circle is :", ans)

if __name__ == "__main__":
    main()
