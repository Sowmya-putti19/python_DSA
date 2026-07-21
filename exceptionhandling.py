# x=int(input("enter a number:"))
# y=int(input("enter a number:"))
# try:
#     print(x/y)
# except ZeroDivisionError as e:
#     print("Error",e)
# except ValueError as e:
#     print(e)
# finally:
#     print("done")
# for i in range(5):
#     if i==4:
#         break
#     print(i)
# else:
#     print("done")
#to throw Error
# a=int(input("enter a number:"))
# if a<0:
#     raise ValueError("number is negative")
# else:
#     print(a)
#task1
##keep asking valid integer number
##if not valid integer number,print error
# a=(input("enter an integer:"))
# try:
#     print("valid integer")
# except ValueError as e:
#     print("ot a valid integer")
# while True:
#     num = input("Enter an integer: ")

#     if num.isdigit():
#         print("Valid integer entered:", int(num))
#         break
#     else:
#         print("Error: Please enter a valid integer.")
l =[1,2,3,4,5,6,7,8,9,10]
try:
    print(l[10])
except IndexError as e:
    print(e)