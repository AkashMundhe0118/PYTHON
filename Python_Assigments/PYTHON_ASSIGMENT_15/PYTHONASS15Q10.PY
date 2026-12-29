## " wirte a lambda function using filter() which accepts list of numbers and and returns count of even numbers"## 

check_even=lambda no:no%2==0
   
def main():
    data=list()
    size=int(input("enter the number of elements:"))

    print("enter the elements:")

    for i  in range(size):
        no=int(input())
        data.append(no)
    print(data)

    fdata=list(filter(check_even,data))

    print("data after filter:",fdata)
    print("Count of even numbers:", len(fdata))

    




if __name__=="__main__":
    main()