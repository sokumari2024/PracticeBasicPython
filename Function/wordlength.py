string1=input("Enter a string: ")
Num=int(input("Enter a number: "))
words=string1.split()
def wordlength(words):
    for word in words:
        if len(word)==Num:
            print(word,end=" ")
wordlength(words)