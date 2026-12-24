##"write a code that accept one number and check wether it is prime or not"## 

def prime(no):
    if no >1:
        for i in range(2, no):
            if (no%i == 0):
                return False
        return True 


def main():
    no = int(input("Enter a number: "))
    
    
    if prime(no):

        print("The number is prime.")
    else:
        print("The number is not prime.")

if __name__ == "__main__":
    main()

        