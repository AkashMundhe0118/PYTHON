## " wirte a lambda function using filter() which accepts list of strings and and returns strings whose length is 5 "## 

length=lambda string: len(string)==5  
   
def main():
    data=list()
    size=int(input("enter the number of strings:"))

    print("enter the elements:")

    for i  in range(size):
        no=(input())
        data.append(no)
    print(data)

    fdata=list(filter(length,data))

    print("data after filter no:",fdata)




if __name__=="__main__":
    main()