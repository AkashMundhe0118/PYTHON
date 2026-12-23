#### write a program that accept a one number and print all even numbers up to that number"

def checkeven(no):
    for i in range(1, no+1):
        if(i % 2 == 0):
            print(i)

def main():
    no = int(input("Enter a number: "))
    
    checkeven(no)

if __name__ == "__main__":
    main()