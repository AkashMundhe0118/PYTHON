## " wirte a lambda function using filter() which accepts list of numbers and and returns list of odd numbers"## 

check_odd=lambda no:True if no%2!=0 else False
   
def main():
    data=list()
    size=int(input("enter the number of elements:"))

    print("enter the elements:")

    for i  in range(size):
        no=int(input())
        data.append(no)
    print(data)

    fdata=list(filter(check_odd,data))

    print("data after filter no:",fdata)




if __name__=="__main__":
    main()