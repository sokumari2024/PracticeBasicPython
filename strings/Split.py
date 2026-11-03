a="ab-cd_d"
List=[]


for items in (a.split("-")):
    for item in items.split("_"):
        List.append(item)
print(List)

