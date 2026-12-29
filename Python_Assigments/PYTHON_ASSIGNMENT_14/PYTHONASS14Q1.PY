"write a  function that accepts one number and returns its square"

square=lambda no: no** 2



def main():
    no= int(input("Enter a number: "))
    result = square(no)
    print(f"The square of {no} is {result}")

if __name__ == "__main__":
    main()