"write a  function that accepts two numbers and returns multiplication"


multiplication=lambda no1,no2 : no1*no2



def main():
    no1= int(input("Enter a number: "))
    no2= int(input("Enter a number: "))

    result = multiplication(no1,no2)

    print("The multiplication of",no1, "and", no2 ,"is", result)

if __name__ == "__main__":
    main()