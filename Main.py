from Bank_Account import BankAccount

B=BankAccount("Mithra",12345,"AC_13032005",50000)
print("----------------------------Banking System-------------------------------")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. Transaction History")
print("5. Mini-statement")
print("6. exit")
print()

while True:
    choice=input("Enter your Choice: ")
    
    if choice=="1":
        B.check_balance()
    elif choice=="2":
        try:
            amount = float(input("Enter Deposit Amount : ₹"))
            B.deposit(amount)

        except ValueError:
            print("Enter Valid Amount")
            
    elif choice=="3":
            try:
                amount = float(input("Enter Withdraw Amount : ₹"))
                B.withdraw(amount)

            except ValueError:
                print("Enter Valid Amount")

    elif choice=="4":
        B.transaction_history()
            
    elif choice=="5":
        B.mini_statement()
        
    elif choice=="6":
        print("Thank you for using our Banking System...")
        break
        
    else:
        print("Enter valid choice")