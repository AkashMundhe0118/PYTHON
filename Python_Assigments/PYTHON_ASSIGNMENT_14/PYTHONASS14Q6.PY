"write a lambda function that accept one  number and returns wether it is even or not"

odd_number= lambda no:  True if no%2!=0  else False


def main():

    no= int(input("Enter a number:"))
    
    result = odd_number(no)

    print(" number is odd :",result)
 
if __name__ == "__main__":
    main()