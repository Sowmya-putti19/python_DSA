# n=5
# for i in range(n):
#     for  j in range(n):
#         print("*",end=" ")
#     print()
#RIGHT ANGLED TRIANGLE.......................................
# n=5
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()    
#INVERTED RIGHT ANGLED TRIANGLE..................
# n=5
# for i in range(n):
#     for j in range(n-i):
#         print("*",end=" ")
#     print()
#Diamond pattern................. 
# rows = 5

# # Top half of the diamond
# for i in range(rows):
#     print(" " * (rows - i - 1) + "* " * (i + 1))
    
# # Bottom half of the diamond
# for i in range(rows - 1, 0, -1):
#     print(" " * (rows - i) + "* " * i)  or
# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print("*",end="")
#     for j in range(2*i+1):
#         print("*",end="")
#     print()
# for i in range(n-2-1):
#     for j in range()
#ARMSTRONG NUMBER.......................
# num=250
# power=len(str(num))
# temp=num
# sum=0
# while temp>0:
#     digit = temp % 10
#     sum += digit ** power
#     temp //= 10
# if num == sum:
#     print(f"{num} is an Armstrong number")
# else:
#     print(f"{num} is not an Armstrong number")
#Hollow square pattern............
    # """* * * * *
    #    *       *
    #    *       *
    #    * * * * *
    # """
# n=5
# for i in range(n):
#     for j in range(n):
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
#PASCALS PATTERN...............
#            1
#         1     1
#      1     2      1
#   1     3     3      1
# 1    4     6     4      1



    