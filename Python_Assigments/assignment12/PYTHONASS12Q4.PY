## "write a program that accept a number and print all numbers from 1 to that number" ##


def numbers(no):
     for i in range(1,no+1):
         print(i)


def main():

    no=int(input("Enter a number: "))


    ans=("numbers from 1 to", no, "are:", numbers(no))


    

if __name__=="__main__":
    main()