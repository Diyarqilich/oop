#N1

# class Car :
#     def __init__(self,model,yil):
#         self.model=model
#         self.yil=yil
#     def __str__(self):
#         return f'{self.model}, modeli {self.yil}, yili : '
# bmw=Car('m8',2010)
# print(bmw.model)
# print(bmw.yil)
# print(bmw)

#N2

# class Student :
#     def __init__(self,ism,yosh):
#         self.ism=ism
#         self.yosh=yosh
#     def obyekt(self) :
#         return f'ism : ,{self.ism}, yosh : ,{self.yosh}'
# ob=Student('Diyar','Payzillaev')
# print(ob.ism)
# print(ob.yosh)
# print(ob)

#N3

# class Rectangle :
#     def __init__(self,uzinlik,kenglik):
#         self.uzinlik=uzinlik
#         self.kenglik=kenglik
#     def area(self) :
#         return f'{self.uzinlik*self.kenglik}'
# pa=Rectangle(10/27)
# print(pa.area())

#N4

# class Phone :
#     def __init__(self,model,hotira):
#         self.model=model
#         self.hotira=hotira
#     def telphone(self,konstruktor) :
#         return f'model {self.model}----hotirasi {self.hotira} va {konstruktor}'
# ph=Phone('redmi',256)
# print(ph.telphone('tel yaratildi :)'))

#N5

# class BankAccount :
#     def __init__(self,balans) :
#         self.balans=balans
#     def bank(self,konstruktor) :
#         return f'balans : {self.balans} va {konstruktor}'
# bn=BankAccount(200000000)
# print(bn.bank('hisob ochildi !'))

#N6

# class Store :
#     def __init__(self,tax=12):
#         self.tax=tax
#     def __str__(self):
#         return f'{self.tax}'
# st=Store()
# print(st.__str__('mashxulotlar sonni : '))

#N7

# class School :
#     country='Uzbekistan'
#     def __init__(self,birinchi,ikkinchi,uchinchi):
#         self.birinchi=birinchi
#         self.ikkinchi=ikkinchi
#         self.uchinchi=uchinchi
# sc=School('diyar','qilich','sardor')
# print(sc.birinchi)
# print(sc.ikkinchi)
# print(sc.uchinchi)
# print(sc.country)

#N8

# class Worker :
#     company='karzinka'
#     def __init__(self,ism,lavozim):
#         self.ism=ism
#         self.lavozim=lavozim
# wr=Worker('diyar','pas')
# print(wr.ism)
# print(wr.lavozim)
# print(wr.company)

#N9

# class Car :
#     cont=0
#     def __init__(self,op1,op2,op3):
#         self.op1=op1
#         self.op2=op2
#         self.op3=op3
#     def ob(self) :
#         return f'{self.op1}, {self.op2}, {self.op3}'
# ss=Car('b','m','w')
# print(ss.cont)

#N10

# class University :
#     max_student=100
#     def __init__(self,talaba1,talaba2,talaba3):
#         self.talaba1=talaba1
#         self.talaba2=talaba2
#         self.talaba3=talaba3
# talabalar=University('matematika talaba','fizika talaba','ximiya talaba')
# print(talabalar.talaba1)
# print(talabalar.talaba2)
# print(talabalar.talaba3)
# print(talabalar.max_student)