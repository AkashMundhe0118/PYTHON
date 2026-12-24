##"write a code that accept one number and calculate the sum of its digits"##

def sum_digits(no):
    
    sum=0

    while no>0:
        digit=no%10
        sum+=digit
        no//=10
    return sum

def main():
    no=int(input("Enter a number: "))

    ans=sum_digits(no)

    print("The sum of digits in",no,"is:",ans)

if __name__=="__main__":
    main()