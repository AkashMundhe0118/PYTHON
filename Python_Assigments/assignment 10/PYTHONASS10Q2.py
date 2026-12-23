## write a program that accept a one number and give the sum of first natural numbers .##

def sum_natural(no):
    result = 0
    for i in range(1, no+1):
        result += i
    return result

def main():
    no = int(input("Enter a number: "))
    result = sum_natural(no)

    print("Sum of first natural numbers is:", result)

if __name__ == "__main__":
    main()