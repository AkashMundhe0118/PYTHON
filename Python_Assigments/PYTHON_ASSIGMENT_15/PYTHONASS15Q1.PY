## " wirte a lambda function using map() which accepts list of numbers and and returns list squares of numbers"## 

square=lambda no:no**2
   
def main():
    data=list()
    size=int(input("enter the number of elements:"))

    print("enter the elements:")

    for i  in range(size):
        no=int(input())
        data.append(no)
    print(data)

    mdata=list(map(square,data))

    print("data after square each no:",mdata)




if __name__=="__main__":
    main()