## write a program that accept a one number and give multiplication table.##

def multiplication_table(no):
    for i in range(1, 11):
        print(no*i)

def main():
    no = int(input("Enter a number: "))
    print("Table for no is:",no)

    multiplication_table(no)


if __name__ == "__main__":
    main()