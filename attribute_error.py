class Student:
    def __init__(self,name,rno):
        self.name=name
        self.rno=rno
    # def getstudentinfo(self):
    #     print(self.name)
    #     print(self.rno)

s1=Student("kane",876)
# s1.getstudentinfo(
print(s1.school)

class Myclass:
    def __init__(self,value):
        self.value=value

obj=Myclass(10)
try:
    print(obj.value)
except AttributeError as a1:
    print(a1)
else:
    print("Hello this")