# try:  
#     a=(input("enter the a value:"))
#     b=int(input("enter the b value:"))
#     result=a/b
# except ZeroDivisionError:
#     print("zero division error")
# except SyntaxError:
#     print("synatx error")
# except ValueError:
#     print("value error")
# except TypeError:
#     print("type error")
# else:
#     print("code completed")        



# class Harshitha(Exception):
#     pass
# try:
#     a=int(input("enter a value:"))
#     b=int(input("enter b value:"))
#     result=a/b
#     raise Harshitha("this is invalid")
# except Harshitha as e:
#     print("the error is",e)            
# except ZeroDivisionError:
#     print("error")


# class InvalidAgeError(Exception):
#     pass
# try:
#     age=int(input("enter the age:"))
#     if age<18:
#         raise InvalidAgeError("this is invalid age")
#     else:
#         print("the age is above 18",age)

# except  InvalidAgeError as e:
#     print("error!",e)    

class InvalidBalance(Exception):
    pass
 
try:
    balance=int(input("enter the balance:"))
    withdrawl=int(input("enter the withdrawl amount:"))
    if balance>1000:
        balance-=withdrawl
        print(balance)
    else:
        raise InvalidBalance("this is invalid")
    
except InvalidBalance as e:
    print("error!",e)    
