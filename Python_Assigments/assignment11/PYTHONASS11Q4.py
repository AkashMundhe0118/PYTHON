## "write a program that accept a number and print reverse of it" ##

def reverse(no):

    result=0


    while no>0:
        digit=no%10
        result=result*10+digit
        no//=10
    return result



def main():

    no=int(input("Enter a number: "))

    ans=reverse(no)

    print("The reverse of",no,"is:",ans)



if __name__=="__main__":
    main()