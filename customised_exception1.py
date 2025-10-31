class InsufficientFundsError(Exception):
    def __init__(self,error):
        self.error=error

bal=int(input("Enter your bank balance:"))
withdraw_amount=int(input("Enter withdrawal amount:"))
if (withdraw_amount<bal):
    print("Sufficient Funds Go ahead with withdrawal")
else:
    raise InsufficientFundsError("Insufficient funds can't proceed with withdrawal")
print("thank you")

print("-----------------------------------------------------------------------------------")

class InsufficientFundsError(Exception):
    def __init__(self,error):
        self.error=error

bal=int(input("Enter your bank balance:"))
withdraw_amount=int(input("Enter withdrawal amount:"))
if (withdraw_amount<bal):
    print("Sufficient Funds Go ahead with withdrawal")
else:
    try:
        raise InsufficientFundsError("Insufficient funds can't proceed with withdrawal")
    except InsufficientFundsError as e1:
        print(e1)
print("thank you ")
