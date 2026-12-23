##CHECK THE number ID DIVISIBLE by 5 AND 3 using function##

def divisible(no):
    if no % 3 == 0 and no % 5 == 0:
        return True
    else:
        return False

def main():

    no=int(input("Enter the number: "))

    if divisible(no):
        print("The number is divisible by  3 and 5.")
    else:
        print("The number is not divisible by  3 and 5.")

if __name__ == "__main__":
    main()

