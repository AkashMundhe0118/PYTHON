## "write a program that accept a number and print all numbers from that number to 1" ##

def numbers(no):
     for i in range(no,0,-1):
         print(i)


def main():

    no=int(input("Enter a number: "))

    ans=("numbers from", no, "to 1 are:", numbers(no))


if __name__=="__main__":
    main()