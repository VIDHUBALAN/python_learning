balance = 5000
i = 1
while True:
   print("====ATM MENU====")
   print("1. Check Balance")
   print("2. Withdraw Money")
   print("3. Deposit Money")
   print("4. Exit")
   c = int(input("Enter your choice: = "))

   if c == 1:
      print("Balance: ", balance)

   elif c == 2:
      withdraw = int(input("Enter the amount:$ ")) 
      if withdraw <= 0:
         print("Invalid amount") 
      elif withdraw <= balance:
         balance -= withdraw
         print("Balance: ", balance)
      else:
         print("Insufficent balance")


   elif c == 3:
      amount = int(input("Enter the amount:$ "))
      if amount <= 0:
         print("Invalid amount")
      else:
        balance += amount
      print("Balance: ", balance)
      

   elif c == 4:
      print("Thank you")
      break
   else:
      print("invalid choiceS")
