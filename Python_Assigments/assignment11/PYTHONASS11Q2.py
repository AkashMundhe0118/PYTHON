## "write a code that accept one number and count the number of digits in it" ##


def count_digits(no):

    count = 0
    
    if no == 0:
        return 1

    while no > 0:
        no //= 10
        count += 1
    return count

def main():
    no = int(input("Enter a number: "))

    ans = count_digits(no)

    print("The number of digits in", no, "is:", ans)

if __name__ == "__main__":
    main()