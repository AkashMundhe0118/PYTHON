## write a program that accept a one number and give the factorial of that number


def factorial(no):
    result = 1
    for i in range(1, no+1):
        result *= i
    return result

def main():
    no = int(input("Enter a number: "))
    result = factorial(no)

    print("Factorial of no is:", result)

if __name__ == "__main__":
    main()