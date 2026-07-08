class BankAccount:
    def __init__(self,name,pin,acc_no,balance):
        self.name=name
        self.__balance=balance
        self.__pin=pin
        self.acc_no=acc_no
        self.history=[]
    def verify_pin(self):
        pin=int(input("Enter your pin:"))
        if pin==self.__pin:
            return True
        else:
            print("Incorrect pin")
            return False
    def deposit(self,amount):
        if amount<=0:
            print("Invalid amount")
            return
        self.__balance+=amount
        self.history.append(f"Deposited amount {amount}")
        print(f"Deposit amount is {amount}")
        print(f"{amount} deposited successfully!")
        print(f"current balance is {self.__balance}")
        
    def withdraw(self,amount):
         if self.verify_pin():
            if amount<=0:
                print("Invalid amount")
                return
            if amount<=self.__balance:
                self.__balance-=amount
                self.history.append(f"Withdrawn amount {amount}")
                print(f"Withdrawal amount is {amount}")
                print(f"{amount} withdrawn successfully!")
                print(f"Current balance is {self.__balance}")
            else:
                print("Insufficient balance")
            
    def check_balance(self):
           if self.verify_pin():
               print("--------Account details------")
               print(f"Account Holder Name: {self.name}")
               print(f"Account Number: {self.acc_no}")
               print(f"Account Balance: {self.__balance}")
    def transaction_history(self):
        print("-----------Transaction History-----------")
        if len(self.history)==0:
            print("No Transactions yet")
        else:
            for i,transaction in enumerate(self.history,start=1):
                print(f"{i}. {transaction}")

    def mini_statement(self):
        if self.verify_pin():
               print("--------Account details------")
               print(f"Account Holder Name: {self.name}")
               print(f"Account Number: {self.acc_no}")
               print(f"Current Account Balance: {self.__balance}")

               print("--------Transaction History----------")
            
               if len(self.history)==0:
                     print("No Transactions yet")
                
               else:
                
                     for i,transaction in enumerate(self.history,start=1):
                             print(f"{i}. {transaction}")
                

