"write a lambda function that accepts three  number and returns largest number"

greater_num= lambda no1,no2,no3: no1 if no1>no2 and no1>no3 else no2 if no2>no3 else no3  

def main():

    no1= int(input("Enter a number:"))
    
    no2= int(input("Enter a number:"))

    no3= int(input("Enter a number:"))


    result = greater_num(no1,no2,no3)


    print("greater number is :",result)

   
if __name__ == "__main__":
    main()