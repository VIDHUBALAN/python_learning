stocks = {"Rice": 10, "Milk": 8, "Eggs": 20, "Bread": 5, "Soap": 12}
stocks.update({"sugar":15})
stocks.update({"Milk":14})
del stocks["Bread"]

products = stocks.keys()
quantities = stocks.values()
item = stocks.items()

total = 0
i = 0
for i in quantities:
    total += i

high = max(quantities)
for product,quantity in item:
    if quantity == high:
         Highest_stock = product, quantity 

count = 0
for product, quantity in item:
    if quantity > 10:
        count += 1


print("====Inventory report====")
print("Available product:", products)
print("Quantity avalible:", quantities)
print("Items            :", item)
print("Total stock      :", total)
print("Highest stock    :", Highest_stock)
print("Product above 10 :",count)
