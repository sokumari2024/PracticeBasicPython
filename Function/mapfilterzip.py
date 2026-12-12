from functools import reduce


List1=[1,2,3,4,5]
List2=['Bob','Alice','John','Mike','David']
List3=[1,2,3,4,5]

squarelist=list(map(lambda x: x**2,List1))
print(f"Square of each element in List1: {squarelist}")
namelength=list(filter(lambda x: len(x) > 3, List2))
print(f"Length of names in List2 with more than 3 characters: {namelength}")
mul=reduce(lambda x,y: x*y,List3)
print(f"Product of all elements in List3: {mul}")