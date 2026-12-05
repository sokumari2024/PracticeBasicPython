height=[144,167,189,170,190,150,165,178,200,130]

def height_category(height):
    if height < 150:
        return "S"
    elif 150 <= height < 180:
        return "M"
    elif 180 <= height :
        return "L"

#categories = list(map(height_category, height))
categories = list(map(lambda h: height_category(h), height))
print(categories)