## "write a program that accept a length and width and print the area of the rectangle" ##


def area(length, width):
    result = 0
    return length * width
    return result

def main():

    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))


    ans = ("The area of the rectangle is:", area(length, width))
    print(ans)

if __name__ == "__main__":
    main()

