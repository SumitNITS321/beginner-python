#Create enrollment class that takes name & marks of 3 subjects as arguments in constructor. Then create a method to print the average.
class Enrollment:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def average(self):
        sum=0
        for i in self.marks: sum+=i
        print("Avg:",float(sum/len(self.marks)))
        #print(f"Avg: {sum/len(self.marks):.2f}")
e1 = Enrollment('Tory',[99,98,98])
e1.average()
#Create Account class with 2 attributes - balance & account no.
#Create methods for debit, credit & printing the balance
class Account:
    def __init__(self,number,balance = 0.00):
        self.balance = balance
        self.number = number
    def credit(self,cr):
        self.balance+=cr
    def debit(self,dr):
        self.balance-=dr
    def getinfo(self):
        print("You have",self.balance)
acc1 = Account(123456789)
acc1.credit(5000)
acc1.getinfo()

class Account:
    balance = 0.00  # shared by all accounts

    @classmethod
    def credit(cls, cr):
        cls.balance += cr

    @classmethod
    def debit(cls, dr):
        cls.balance -= dr

    @classmethod
    def getinfo(cls):
        return cls.balance

# Now you can call without creating an object: using @classmethod
Account.credit(5000)
print(Account.getinfo())
# @staticmethod also, for methods that don't need self or cls