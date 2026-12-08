product = {}

while True:
     add = input("Enter a product name: ")
     if add == "done":
      break
     quantity = int(input("Enter the quantity: "))
     price = int(input("Entr a price: "))
     product[add] = quantity, price
print()
print("===Product Detail===")
item = product.items()
total = 0
for i,j in item:
    print(f"{i} : {j}")
    total += j[0]*j[1]

if total > 500:
   discount = total*(10/100)
else:
   discount = 0

final = total - discount

print()
print("===Shopping Bill===")
print("Total Price:", total)
print("Discount Price:", discount)
print("Final Amount:", final)