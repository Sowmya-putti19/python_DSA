# class A:
#     def __init__(self,name,age,gender):
#         self.__name=name #private variable can be accessed inside of same class which defines with __
#         self.__age=age #protected variable can be accessed inside of same class which defines with __
#         self.gender=gender #pulic variable can be accesed inside of same class and outside of all classes which defines with no prefix
#     def display(self):
#         print(a1.__name)
#         print(a2.__age)
#         print(a2.gender)      
# a1=A("sowmya",20,"female")
# a2=A("hema",21,"female")
# print(a1.display())
#Abstraction
# from abc import ABC,abstractmethod
# class BankAccount(ABC):
#     def __init__(self,balance):
#         self.__balance=balance
#     def deposit(self,amount):
#         self.__balance+=amount
#     def withdraw(self,amount):
#         self.__balance-=amount
#     def getBalanace(self):
#         return self.__balance
#     @abstractmethod
#     def interestcalc(self):
#         pass
# class SavingsAccount(BankAccount):
#     def interestcalc(self):
#         return self.__balance*0.05
#POLORPHISM
class Animal:
    print("Animal Sound")
class Dog(Animal):
    def sound(self):
        print("Woof")
class Cat(Animal):
    def sound(self):
        print("Meowwww")
        