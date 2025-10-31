# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print('*'*i)
#     i=i+1

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print('*'*i)
#     i=i-1

# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print(' '*(n-i)+'*'*i)
#     i=i+1


# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+'*'*i)
#     i=i-1


# n=int(input("enter any number"))
# i=1

# while i<=n:
#     print(' '*(n-i)+' *'*i)
#     i=i+1

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+' *'*i)
#     i=i-1


# year=int(input("enter any number"))
# if (year%4==0 and year%100 !=0) or (year%400==0 and year%100==0):
#     print('leep year')
# else:
#     print('not a leep year')    

# lcm
# x=int(input("enter any number"))
# y=int(input("enter any number"))

# max_no=max(x,y)

# while True:
#     if (max_no%x==0 and max_no%y==0):
#         break
#     max_no=max_no+1

# print(max_no)

# anagram

# x=input("enter any number")
# y=input("enter any number")

# str1=sorted(x)
# str2=sorted(y)

# if str1==str2:
#     print('anagram')

# else:
#     print('not anagram')

# swapping
# x=int(input("enter any number"))
# y=int(input("enter any number"))

# tmp=x
# x=y
# y=tmp
# print('first number is :',x)
# print('second number is: ',y)

# factoriyal

# x=int(input("enter any number"))
# fact=1
# i=1
# while i<=x:
#     fact=fact*i
#     print(fact)
#     i=i+1

# random password
# import random
# def psw():
#     n=int(input("enter any number"))
#     character='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
#     return''.join(random.choice(character) for i in range(n))
# print(psw())

# table print
# start=int(input("enter any number"))
# end=int(input("enter any number"))

# for num in range(start,end+1):
#     print(f" table of {num}")

#     for i in range(1,11):
#         print(f"{num}X{i}={num*i}")

# Example 1: Write a program to display n natural numbers. (In Horizontal-)

# n=int(input("enter any number"))

# for i in range(1,n+1):
#     print(i,end=',')


#Example 2: Write a program to calculate the sum of numbers.

# n=int(input("enter any number"))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
#     print(sum)
