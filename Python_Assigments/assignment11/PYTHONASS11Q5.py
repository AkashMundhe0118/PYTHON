## "write a program that accept a number and check whether it is a palindrome or not" ##


def paindrome(no):

    temp=no
    
    result=0

    while no>0:
        digit=no%10
        result=result*10+digit
        no//=10

    if temp==result:
        return True
    else:
        return False

def main():
    no=int(input("Enter a number: "))

    ans=paindrome(no)

    if ans==True:
        print(no,"is a palindrome")
    else:
        print(no,"is not a palindrome")

if __name__=="__main__":
    main()