 ## "write a program that accept TWO NUMBER  and GIVE ADD,SUB,MULT,DIVISION" ##


def add(no1,no2):
    result=0
    return no1+no2
    return result

def sub(no1,no2):
    result=0
    return no1-no2
    return result

def mult(no1,no2):
    result=0
    return no1*no2
    return result

def div(no1,no2):
    result=0
    return no1/no2
    return result


def main():
    no1=int(input("Enter first number: "))
    no2=int(input("Enter second number: "))

    ans_add=add(no1,no2)
    ans_sub=sub(no1,no2)
    ans_mult=mult(no1,no2)
    ans_div=div(no1,no2)

    print("Addition is:", ans_add)
    print("Subtraction is:", ans_sub)
    print("Multiplication is:", ans_mult)
    print("Division is:", ans_div)


if __name__=="__main__":
    main()