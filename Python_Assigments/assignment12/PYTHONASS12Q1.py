    ## "write a program that accept a CHARACTER  and check whether IT IS VOWEL OR consonant" ##


def  vowel(char):
    
    vowels=['a','e','i','o','u','A','E','I','O','U']

    if char in vowels:
        return True
    else:
        return False

def main():
    char=(input("Enter a character: "))

    ans=vowel(char)

    if ans==True:
        print(char,"is a vowel")
    else:
        print(char,"is consonant")

if __name__=="__main__":
    main()