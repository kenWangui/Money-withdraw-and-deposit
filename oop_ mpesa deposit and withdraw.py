
        
    
class car:
    def __init__(self, name, model):
        self.name = name
        self.model = model

car1 = car('KBU', 'passo')
print('Kens Car Brand: ', car1.model)


car2 = car('KBJ', 'premio')
print('Snoops Car Brand: ', car2.model)


class Mpesa:
    def __init__(self,balance):
         self.__balance = balance
    
    def deposit(self,amount):
         if amount > 0:
           self.__balance += amount
    
    def withdraw(self,amount):
       if 0 < amount <= self.__balance:
           self.__balance -= amount
    
    def get_balance(self):
       return self.__balance


account1 = Mpesa(420)
account1.deposit(150)
print('Account M-pesa Balance: ', account1.get_balance())

account3 = Mpesa(14567)
account3.deposit(570)
print('Kens M-pesa Balance: ', account3.get_balance())
        

account2 = Mpesa(750)
account2.withdraw(300)
print('Ashleys M-pesa Balance: ', account2.get_balance())

account4 = Mpesa(2000)
account4.withdraw(655)
print('Kylers Mpesa Balance: ', account4.get_balance())

