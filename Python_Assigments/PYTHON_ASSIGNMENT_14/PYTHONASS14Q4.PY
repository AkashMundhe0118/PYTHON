"write a lambda function that accepts two  number and returns minimum number"

min_number= lambda no1,no2: no1 if no1<no2  else no2

def main():

    no1= int(input("Enter a number:"))
    
    no2= int(input("Enter a number:"))

    result = min_number(no1,no2)


    print("minimum number is :",result)

   
if __name__ == "__main__":
    main()