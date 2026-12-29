"write a  function that accepts two numbers and returns addition"

addition=lambda no1,no2 : no1+no2



def main():
    no1= int(input("Enter a number: "))
    no2= int(input("Enter a number: "))

    result = addition(no1,no2)

    print("The addition of",no1, "and", no2 ,"is", result)

if __name__ == "__main__":
    main()