class account:
    # constructor for initialization
    def __init__(self,account_number,account_holder,balance):
        self.__account_number = account_number
        self.account_holder = account_holder
        self.__balance = balance

    @property
    def _account(self):
        return self

    @property
    def _accountNumber(self):
        return self.__account_number

    @property
    def _balance(self):
        return self.__balance

    @_balance.setter
    def _balance(self, value):
        self.__balance = value

    def deposit(self,amount):
        if amount>0:
            self.__balance += amount
            print(f"amount deposited is: {amount}, and now balance is: {self.__balance}")
        else:
            print(f"Please enter a positve amount")

    def withdraw(self,amount):
        if amount<= self.__balance and amount >0:
            self.__balance -= amount
            print(f"amount withdrawn is: {amount}, and now balance is: {self.__balance}")
        else:
            print(f"Insufficient Balance")
            
    ## Display account details
    def display(self):
        print(f"Account number is: {self.__account_number}\nBalance is: {self.__balance}")
               
class SavingsAccount(account):
    ## constructor of class SavingsAccount
    def __init__(self,account_number,account_holder,balance,interest_rate):
        super().__init__(account_number,account_holder,balance)
        self.interest_rate = interest_rate
    
    ## Polymorphism - method overriding for display method
    def display(self):
        print(f"Account number is: {self._account._accountNumber}\nBalance is: {self._account._balance}\nInterest rate is: {self.interest_rate}%")

    def addInterest(self):
        interest_amount = (self._account._balance * self.interest_rate)/100
        self._account._balance += interest_amount
        print(f"Interest amount added is: {interest_amount}, and now balance is: {self._account._balance}")


class CurrentAccount(account):
    ## constructor of class CurrentAccount
    def __init__(self,account_number,account_holder,balance,overdraft_limit):
        super().__init__(account_number,account_holder,balance)
        self.overdraft_limit = overdraft_limit

        
    ## Polymorphism - method overriding for withdraw method
    def withdraw(self,amount):
        if amount <= (self._account._balance + self.overdraft_limit) and amount > 0:
            self._account._balance -= amount
            print(f"amount withdrawn is: {amount}, and now balance is: {self._account._balance}")
        else:
            print(f"Insufficient Balance")


    ## Polymorphism - method overriding for display method
    def display(self):
        print(f"Account number is: {self._account._accountNumber}\nBalance is: {self._account._balance}\nOverdraft limit is: {self.overdraft_limit}")

if __name__ == "__main__":
    acc1 = SavingsAccount("SA123","Raman Mishra",18000,3)
    # acc1.deposit(7000)
    # acc1.addInterest()
    # acc1.display()         
    # acc1.withdraw(5000)
    # print()
    # acc1.display()
    acc2 = CurrentAccount("CA123","Tarun Mishra",100000,30000)
    acc2.deposit(6000)
    acc2.withdraw(20000)
    acc2.display()