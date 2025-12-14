from tkinter.font import names


# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self._age = age
#     def info(self):
#         print("Інформація про студента\nІм'я:",self.name,'\nVik',self._age)
#
# class Human:
#     def __init__(self):
#         print(self._age)
#
# class StudentSchool(Student):
#     def __init__(self,name,age,school):
#         super().__init__(name,age)
#         self.school = school
#     def info(self):
#         print('y школі',self.school)
# class StudentUniversial(Student):
#     def __init__(self,name,age,nameUnevesiti):
#         super().__init__(name,age)
#         self.nameUnevesiti = nameUnevesiti
#     def info(self):
#         print('назва закладу',self.nameUnevesiti)

# st = Student('Vasil',20)
# st.info()

# stud = [
#     StudentUniversial('Dima' , 234,'Programer'),
#     StudentSchool('Biba',40,34),
#     Student('Boba', 1)
#
# ]

# for s in stud:
#     print(s.name,'',s._age,end=':')
#     s.info()
#



# class Dani:
#     def __init__(self,password):
#         self.__password = password
#
#     def changePass(self,value):
#         return self.__password == value
# d1 = Dani('123')
# print(d1.changePass('1234567891011121314151617181920'))
# print(d1._Dani__password)
# print(d1._Dani__password)захищені не можна викликати

class Human:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age
    def info(self):

        print("Im'a",self.__name, "\nVik",self.__age)
    def old(self):
        return self.__age>17

class School(Human):
    def __init__(self,name,clas,ball,age):
        super().__init__(name,age)
        self.clas = clas
        self.__ball = ball
    def grade(self):
        return sum(self.__ball)/len(self.__ball)
    def info(self):
        super().info()
        print('Ceredniy ball',self.grade())





class Worker(Human):
    def __init__(self,name,age,stavka,hour):
        super().__init__(name,age)
        self.__stavka = stavka
        self.hour = hour
    def salary(self):
        return self.__stavka *self.hour
    def info(self):
        super().info()
        print('ZP',self.salary())


people=[
    School('Ola',9,[12,2,1,12,12,12,3,4,6],15),
    School('KL:FL',9,[2,2,1,2,4,5,3,4,6],15),
    Worker('wef',21,200,2193),
    Worker('Sigma',41,532,345125)
]

for p in people:
    p.info()
    print('Povno;itni',p.old())







