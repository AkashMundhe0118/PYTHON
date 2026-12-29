"write a lambda function that accept one  number and returns wether it is even or not"

even_number= lambda no:  True if no%2==0  else False


def main():

    no= int(input("Enter a number:"))
    
    result = even_number(no)

    print(" number is even :",result)
 
if __name__ == "__main__":
    main()