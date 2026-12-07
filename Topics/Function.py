
a = int(input("Enter your price: "))
def dis_cal(a):
    discount = a*(10/100)
    final = a - discount
    return {"Original_price": a, "Discount":discount, "Final_price":final}
report = dis_cal(a)
print("Original price:",report["Original_price"])
print("Discont price:", round(report["Discount"]))
print("Final price:", round(report["Final_price"]))
