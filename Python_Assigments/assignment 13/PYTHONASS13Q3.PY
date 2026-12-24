## "write a program that accept a number and print the number is perfect or not" ##


def perfect(no):
    sum = 0

    for i in range(1, no):
        if no % i == 0:
            sum += i
    if sum == no:
        return True
    else:
        return False

def main():
    
    num = int(input("Enter a number: "))

    if perfect(num):
        print(num, "is a perfect number.")
    else:
        print(num, "is not a perfect number.")

if __name__ == "__main__":
    main()