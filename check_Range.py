def ChkPerfect(no):
    sum = 0
    for i in range(1, no):
        if(no % i == 0):
            sum = sum + i

    if(sum == no and no > 0):
        return True
    else:
        return False

def main():
    value = int(input("Enter number : "))

    result = ChkPerfect(value)

    if(result == True):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()
