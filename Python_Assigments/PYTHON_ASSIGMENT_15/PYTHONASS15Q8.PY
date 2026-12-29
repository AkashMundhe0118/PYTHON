## " wirte a lambda function using filter() which accepts list of numbers and and returns IT IS DIVISIBLE BY BOTH  3 AND 5 "## 

DIVISIBLE_BY=lambda no: no%3==0 and no%5==0 
   
def main():
    data=list()
    size=int(input("enter the number of elements:"))

    print("enter the elements:")

    for i  in range(size):
        no=int(input())
        data.append(no)
    print(data)

    fdata=list(filter(DIVISIBLE_BY,data))

    print("data after filter :",fdata)




if __name__=="__main__":
    main()