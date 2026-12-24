## "write a program that accept a radius and print the area of the circle" ##


def area(radius,pi=3.14):

    result = 0
    return pi * radius *radius
    return result

def main():

    radius = float(input("Enter the radius of the circle: "))
    


    ans = ("The area of the circle is:", area(radius))
    print(ans)

if __name__ == "__main__":
    main()

