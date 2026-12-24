   ## "write a program that accept a NUMBER  and PRINTS IT FACTORS " ##


def  factors(no):
    
    for i in range(1, no + 1):
        if no % i == 0:
            print(i)

    
def main():

    no=int(input("Enter a number: "))

    ans=factors(no)

    print("Factors of", no, "are:", ans)
             

if __name__=="__main__":
    main()