from functools import reduce
List1=[1,2,3,4,5]
total=reduce(lambda x,y:x+y,List1)
#total=sum(List1)
print(total)