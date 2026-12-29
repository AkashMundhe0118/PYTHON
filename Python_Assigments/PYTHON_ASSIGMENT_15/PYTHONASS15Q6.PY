## " wirte a lambda function using REDUCE() which accepts list of numbers and and returns minimum OF  numbers"## 
from functools import reduce

min_num=lambda no1,no2: no1 if no1<no2 else no2   
def main():
    data=list()
    size=int(input("enter the number of elements:"))

    print("enter the elements:")

    for i  in range(size):
        no=int(input())
        data.append(no)
    print(data)

    rdata=reduce(min_num,data)

    print("data after reduce :",rdata)




if __name__=="__main__":
    main()