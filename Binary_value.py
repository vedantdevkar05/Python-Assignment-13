def DisplayBinary(no):
    binary = bin(no)[2:]
    print("Binary equivalent is :", binary)

def main():
    value = int(input("Enter number : "))

    DisplayBinary(value)

if __name__ == "__main__":
    main()
