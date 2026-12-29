"write a  function that accepts one number and returns its cube"

cube=lambda no : no**3


def main():

    no= int(input("Enter a number: "))
    result = cube(no)
    print(f"The cube of {no} is {result}")


if __name__ == "__main__":
    main()