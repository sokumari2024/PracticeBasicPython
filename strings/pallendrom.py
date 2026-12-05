def pal(s):
    if s == s[::-1]:
        return ("string is pallendrom")
    else:
        return ("string is not a pallendrom")

s=(input("Enter a string to check if it is pallendrom or not: ")).lower()
print(pal(s))
