class BankAccount:
    def __init__(self,owner,password,balance):
        self.owner=owner
        self.__password=password #private
        self._balance=balance  #protected
    def deposit(self,amount):
        self._balance= self._balance+amount
        print(amount,"deposited to you account")
    def __check_passowrd(self,password): #private method
        if self.__password==password:
            return True
        else:
            return False
    @property.setter    
    def reset_password(self,value): #setter
        self.__password=value
        print(self.__password) 
    @property    
    def get_password(self):
        print(self.__password)            
    def widdraw(self,amount,password):
        if(amount>self._balance):
            print("Insufficient balance")   
        else:
            if self.__check_passowrd(password):
                print(self.__password)
                self._balance=self._balance-amount
                print(amount," has been debited from your account") 
            else:
                print("Invalid password")          

acc_01=BankAccount("vir","vir@123",5000)
acc_01.reset_password("vir@3013")
acc_01.get_password()