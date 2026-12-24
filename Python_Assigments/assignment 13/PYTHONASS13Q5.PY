## "write a program that accept a MARKS and PRINT GRADE " ##


def grade(no):
    if no >= 75:
        return "distinction"
    elif no >= 60:
        return "first class"
    elif no >= 50:
        return "second class"
    else:
        return "fail"
    

def main():
    
    no = int(input("Enter marks: "))

    print("Grade of", no, "is", grade(no))

if __name__ == "__main__":
    main()
          