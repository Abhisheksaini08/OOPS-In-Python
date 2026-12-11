class Atm:
    #constructor (special function)->superpower
    def __init__(self):
        self.pin=''
        self.balance=0
        self.menu()
    

    def menu(self):
        user_input=input("""
        Hi how can i help you?
        1. Press 1 to create pin
        2. Press 2 to change pin
        3. Press 3 to check balance
        4. Press 4 to withdraw
        5.Anything else to exit
        """)

        if user_input=='1':
            self.create_pin()
            pass
        elif user_input=='2':
            self.change_pin()
            pass
        elif user_input=='3':
            self.check_balance()
            pass
        elif user_input=='4':
            self.withdraw()
            exit()

    def create_pin(self):
       user_pin=input('enter your pin')
       self.pin=user_pin

       user_balance=int(input('enter balance'))
       self.balance=user_balance

       print('pin created successfuly')
       self.menu()

        
    
    def change_pin(self):
       old_pin=input('enter old pin')

       if old_pin==self.pin:
            new_pin=input('enter your new  pin')
            self.pin=new_pin
            print('pin changed successfully')
            self.menu()
       else:
          print('enter correct old pin')
          self.menu()


    def check_balance(self):
        user_pin=input('enter user pin')
        if user_pin==self.pin:
            print('your balance is',self.balance)
            self.menu()
        else:
            print('chal nikal yahan se')
            self.menu()

    def withdraw(self):
        user_pin=input('enter user pin')
        if user_pin==self.pin:
            print('your balance is',self.balance)
            amt=int(input('enter amount to withdraw'))
            if amt<=self.balance:
                self.balance=self.balance-amt
                print('withdraw sucessfull')
                print('Remaining balance is',self.balance)
            else:
                print("insufficient balance")
        else:
            print('enter correct user pin')
            self.menu()

obj=Atm()