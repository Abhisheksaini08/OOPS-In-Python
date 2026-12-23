# class Atmcopy:
#     def __init__(self):
#         self.pin=''
#         self.balance=0
#         self.menu()

#     def menu(self):
#         user_input=input("""
#         1. click 1 to create a pin
#         2. click 2 to change the pin
#         3. click 3 to check the balance
#         4. click 4 to withdraw
#         5. click anything to exit
#     """)

#         if user_input=='1':
#             self.create_pin()

#         elif user_input=='2':
#             self.change_pin()

#         elif user_input=='3':
#             self.check_balance()

#         elif user_input=='4':
#             self.withdraw()

#             exit()

#     def create_pin(self):
#         user_pin=input("Enter pin or password")
#         self.pin=user_pin
#         print("pin created successfully")

#         user_balance=int(input("Enter balance amount"))
#         self.balance=user_balance
#         print("balance created successfully")

#         self.menu()

#     def change_pin(self):
#         old_pin=input("Enter your old pin")

#         if old_pin==self.pin:
#             new_pin=input("Enter new pin")
#             self.pin=new_pin

#             print("Pin changed successffully")
#             self.menu()
#         else:
#             print("enter correct pin")
#             self.menu()

#     def check_balance(self):
#         user_pin=input("enter user_pin")
#         if user_pin==self.pin:
#             print("your balance is",self.balance)
#             self.menu()
#         else:
#             print("enter correct pin ")
#             self.menu()

#     def withdraw(self):
#         user_pin=input("enter user pin")

#         if user_pin==self.pin:
#             print("your balance is",self.balance)

#             amount=int(input("enter amount to withdraw"))

#             if amount<=self.balance:
#                 self.balance=self.balance-amount
#                 print("amount withdrawn successfully")
#                 print("your remaining amount is",self.balance)
#                 self.menu()
#             else:
#                 print("insufficient balance")
#                 self.menu()
#         else:
#             print("enter corrrect pin")
#             self.menu()

# obj=Atmcopy()   


class Fraction:
    def __init__(self,x,y):
        self.num=x
        self.den=y

    def __str__(self):
        return '{}/{}'.format(self.num,self.den)

    def __add__(self, other):
        new_num=self.num*other.den + other.num * self.den
        new_den=self.den*other.den
        return '{}/{}'.format(new_num,new_den)

    def __sub__(self, other):
        new_num=self.num*other.den - other.num * self.den
        new_den=self.den*other.den
        return '{}/{}'.format(new_num,new_den)

    def __mul__(self, other):
        new_num=self.num * other.num 
        new_den=self.den*other.den
        return '{}/{}'.format(new_num,new_den)

    def __truediv__(self, other):
        new_num=self.num*other.den + other.num*self.den
        new_den=self.den*other.den
        return '{}/{}'.format(new_num,new_den)
        

fr1=Fraction(3,4)
fr2=Fraction(3,4)
print(fr1+fr2)
print(fr1-fr2)
print(fr1*fr2)
print(fr1/fr2)