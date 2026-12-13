import numpy as np
price=np.array([100,200,300,400,500])
print(f"Price array: {price}")
budget=300
def buyproduct(price):
    canafford=np.any(price<budget)
    if canafford:
        print("Yes, you can buy a product")
    else:
        print("No, you cannot buy a product")

    return price[price<budget]

prodpuchase=buyproduct(price)
print(f"Products you can buy: {prodpuchase}")