class MarksOutOfRangeError(Exception):
    def __init__(self,error):
        self.error=error

marks=int(input("Enter marks:"))
if 0<=marks<=100:
    print("Entered marks are valid")
else:
    raise MarksOutOfRangeError("Entered marks are out of range")
print("Teacher entered marks")

print("--"*20)

class MarksOutOfRangeError(Exception):
    def __init__(self,error):
        self.error=error

marks=int(input("Enter marks:"))
if 0<=marks<=100:
    print("Entered marks are valid")
else:
    try:
        raise MarksOutOfRangeError("Entered marks are out of range")
    except MarksOutOfRangeError as m:
        print(m)
print("Teacher entered marks")