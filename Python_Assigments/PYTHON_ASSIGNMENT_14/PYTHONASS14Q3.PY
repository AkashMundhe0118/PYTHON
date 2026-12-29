"write a lambda function that accepts two  number and returns maximun number"

max_number=lambda no1,no2: no1 if no1>no2  else no2

def main():
    no1= int(input("Enter a number:"))
    no2= int(input("Enter a number:"))

    result = max_number(no1,no2)

    print("maximum number is :",result)

   
    


if __name__ == "__main__":
    main()