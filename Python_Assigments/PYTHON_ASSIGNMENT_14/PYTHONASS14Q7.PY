"write a lambda function that accept one  number and returns true if it is divisible by 5"

divisible_by_5= lambda no:  True if no%5==0  else False


def main():

    no= int(input("Enter a number:"))
    
    result = divisible_by_5(no)

    print(" number is divisible by 5 :",result)
 
if __name__ == "__main__":
    main()