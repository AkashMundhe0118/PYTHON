## "write a program that accept a number and print the BINARY equivalent" ##


def binary(no):
    
    return bin(no)[2:]  # Remove the '0b' prefix

def main():
    
    no = int(input("Enter a number: "))

    print("Binary equivalent of", no, "is", binary(no))

if __name__ == "__main__":
    main()
        