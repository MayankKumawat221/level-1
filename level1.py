#  Q1

# name = input("Enter your Name")
# age = int(input("Enter your age"))

# print("My name is",name,"and I am",age,"years old.")


# Q2

# a = int(input("Enter first number :"))
# b = int(input("Enter second number :"))

# print("sum :",a+b)
# print("sub :",a-b)
# print("mul :",a*b)
# print("div :",a/b)


# Q3

# a = int(input("Enter first number :"))

# if(a%2==0):
#     print("Given number is even")
# else:
#     print("Given number is odd")


# Q4

# a = int(input("Enter number :"))

# if(a<0):
#     print("Given number is negative")
# elif(a>0):
#     print("Given number is positive")
# else:
#     print("Given number is zero")


# Q5

# a = int(input("Enter first number :"))
# b = int(input("Enter second number :"))
# c = int(input("Enter third number :"))

# if(a>b and a>c):
#     print(a,"is the largest number among all three ")
# elif(b>c):
#     print(b,"is the largest number among all three ")
# else:
#     print(c,"is the largest number among all three ")


# Q6

# a = int(input("Enter first number :"))
# b = int(input("Enter second number :"))
# c = int(input("Enter third number :"))

# if(a<b and a<c):
#     print(a,"is the smallest number among all three ")
# elif(b<c):
#     print(b,"is the smallest number among all three ")
# else:
#     print(c,"is the smallest number among all three ")


# Q7

# a = int(input("Enter the number"))

# if(a%5==0 and a%7==0):
#     print("Given number is divisible by both 5 and 7")
# else:
#     print("Given number is not divisible by both 5 and 7")


# Q8

# marks = float(input("Please your marks:"))

# if(marks>=90):
#     print("Grade = A")
# elif(marks>=80):
#     print("Grade = B")
# elif(marks>=70):
#     print("Grade = C")
# else:
#     print("Grade = D")


# Q9

# marks = float(input("Please your marks:"))

# if(marks>=90):
#     print("Grade = A+")
# elif(marks>=80):
#     print("Grade = A")
# elif(marks>=70):
#     print("Grade = B+")
# elif(marks>=60):
#     print("Grade = B")
# elif(marks>=50):
#     print("Grade = C+")
# elif(marks>=40):
#     print("Grade = C")
# elif(marks>=30):
#     print("Grade = D+")
# else:
#     print("Grade = D")


# Q10

# num = int(input("Enter the number which you want to print first 10 multiple:"))

# for i in range(1,11):
#     print(num*i,end="  ")


# Q11

# for i in range(1,101):
#     print(i,end="  ")


# Q12

# for i in range(100,0,-1):
#     print(i,end="  ")


# # Q13

# for i in range(1,101):
#     if(i%2==0):
#        print(i,end="  ")


# # Q14

# for i in range(1,101):
#     if(i%2!=0):
#        print(i,end="  ")


# # Q15

# sum=0
# for i in range(1,101):
#     sum+=i
# print(sum)


# Q16

# n=int(input("Enter the number which you want to sum :"))
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print(sum)


# Q17

# n=int(input("Enter the number which you want to sum :"))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)


# Q18

# num = int(input("Enter the number which you want to print first 10 multiple:"))

# for i in range(1,11):
#     print(num ,"*",i,"=",num*i)


# Q19

# num = int(input("Enter the number which you want to print square of first n number:"))

# for i in range(1,num+1):
#     print(i**2)


# Q20

# num = int(input("Enter the number which you want to print cube of first n number:"))

# for i in range(1,num+1):
#     print(i**3)


# Q21

# string = input("Enter the string which you have to find length")
# print(len(string))


# Q22

# string = input("Enter the string which you have to print first and last character :")
# n=len(string)
# print(string[0],string[n-1])


# Q23

# string = input("Enter the string which you have to reverse :")

# for i in range(len(string)-1,-1,-1):
#     print(string[i],end="")


# Q24

# string = input("Enter the string which you have to reverse :")
# new =""

# for i in range(len(string)-1,-1,-1):
#     new+= string[i]

# if(new==string):
#     print("Palidrome")
# else:
#     print("Not Palidrome")


# Q25

# string = input("Enter the string which you have to count the occurance of character :")
# print(string.count("a"))


# Q26

# string = input("Enter the string which you have to first index :")
# print(string.index("a"))


# Q27

# string = input("Enter the string which you have to find that can string can start with any particular word :")
# print(string.startswith("Sa"))


# Q28

# string = input("Enter the string which you have to find that can string end with any particular word :")
# print(string.endswith("li"))


# Q29

# string = input("Enter the string which you have to replace one word by another word :")
# print(string.replace("Mali","Kumawat"))


# Q30

# count=0
# string = input("Count the total number of vowel in any string :")
# for char in string:
#     if(char=="a" or char=="e" or char=="i" or char=="o" or char=="u"):
#         count+=1
# print(count)


# Q31

# list = [1,2,3,4,5,6,7,8,9,10]
# sum=0
# for i in list:
#     sum+=i
# print(sum)


# Q32

# list = [1,2,3,4,5,6,7,8,9,10]
# max=list[0]
# for i in list[1:9]:
#     if(max < list[i]):
#         max=list[i]
# print(max)


# Q34

# list = [1,2,3,4,5,6,7,8,9,10]
# even_count=0
# for i in list[0:9]:
#     if(list[i]%2==0):
#         even_count+=1
# print(even_count)


# Q35

# list = [1,2,3,4,5,6,7,8,9,10]
# odd_count=0
# #print(list[0])
# i=0
# while(i<len(list)):
#     if(list[i]%2!=0):
#         print(list[i])
#         odd_count+=1
#     i+=1
# print(odd_count)


# Q36

# list = [1,2,3,4,5,6,7,8,9,10]
# print(list)
# list.reverse()
# print(list)


# Q37

# list = [1,6,2,7,3,8,4,9,5,10]

# list.sort()
# print(list)


# # Q38

# list = [1,6,2,7,3,8,4,9,5,10]

# list.sort(reverse=True)
# print(list)


# Q39

# list=[1,2,3,4,5,6,7,8,9,10]
# num = int(input("Enter the number which you want to find in the list :"))
# flag=False
# for i in list:
#     if(i==num):
#        print(True)
#        flag=True
# if(flag==False):
#     print(False)


# Q40

# list=[1,2,3,4,5,6,7,8,9,10]
# num = int(input("Enter the number which you want to find index in the list :"))

# print(list.index(num))


# Q41

# list=[1,2,3,4,5,6,5,8,9,10]
# num = int(input("Enter the number which you want to find index in the list :"))

# count=0
# for i in list:
#     if(i==num):
#        count+=1
# print(count)


# Q42

# list1=[1,1,1,2,2,3,4,4,4,5,6,7,7,7,7,8,9,0,0,0]
# list2=[]

# flag=False
# for i in list1:
#     for j in list2:
#         if(i==j):
#             flag =True
#             break
#     if(flag==False):
#         list2.append(i)
#     flag=False
# print(list2)


# Q43

# list1 =[1,2,3,4,5]
# list2=[6,7,8,9,10]
# print(list1+list2)


# Q44

# list =[1,2,3,4,5,6,7,8,9,10]
# sum=0
# for i in list:
#     sum+=i
# print(sum)


# Q45

# list1 =[1,2,3,4,5,6,7,8,9,10]
# list2 =list1.copy()
# list2.reverse()

# if(list1==list2):
#     print("Given list is palidrome")
# else:
#     print("Given list is not palidrome")


# Q46

# dictionary = {
#     "Name" : "Mayank Kumawat",
#     "Age" : 20,
#     "Marks" : 99.99
# }
# print(dictionary)
# print([dictionary])


# Q47

# student ={
#     "Name" : "Mayank Kumawat",
#     "Age" : 20,
#     "Marks" : 99.99
# }

# student["city"]="sirohi"
# print(student)


# Q48

# student ={
#     "Name" : "Mayank Kumawat",
#     "Age" : 20,
#     "Marks" : 99.99
# }

# student["city"]="sirohi"
# print(student)

# for i in student.keys():
#     print(i)


# Q49

# student ={
#     "Name" : "Mayank Kumawat",
#     "Age" : 20,
#     "Marks" : 99.99
# }

# student["city"]="sirohi"
# print(student)

# for i in student.values():
#     print(i)


# Q50

# student ={
#     "Name" : "Mayank Kumawat",
#     "Age" : 20,
#     "Marks" : 99.99
# }

# student["city"]="sirohi"
# print(student)

# for i in student.items():
#     print(i)


# Q51

# student ={
#     "Name" : "Mayank Kumawat",
#     "Age" : 20,
#     "Marks" : 99.99
# }

# student["city"]="sirohi"
# #print(student)
# find = "State"
# flag=False
# for i in student.keys():
#     if(find==i):
#         print("Yes Exists")
#         flag=True
#         break
# if(flag==False):
#     print("Dont exists")


# Q52

# student = {
#     "Name" : "Sanjana Kumawat",
#     "Age" : 21
# }

# marks = {}
# marks["Physics"]=100
# marks["Chemistry"]=99
# marks["Maths"]=98

# student.update(marks)

# print((student["Physics"]+student["Chemistry"]+student["Maths"])/3)


# Q53

# student = {
#     "Name" : "Sanjana Kumawat",
#     "Age" : 21
# }

# marks = {}
# marks["Physics"]=100
# marks["Chemistry"]=99
# marks["Maths"]=98

# student.update(marks)
# print(student.keys())
# sum=0
# for i in marks.values():
#         sum+=i
# print(sum)


# Q54

# students = {}
# students["Mayank Kumawat"]={"Chemistry":100,"Physics":99,"Maths":97} 
# students["Sanjana Kumawat"]={"Chemistry":96,"Physics":95,"Maths":94} 
# students["Bhavika Kumawat"]={"Chemistry":93,"Physics":92,"Maths":91} 
# students["Jatin Kumawat"]={"Chemistry":90,"Physics":89,"Maths":88}  

# for i in students.items():
#     print(i)


# Q55

# students = {}
# students["Mayank Kumawat"]={"Chemistry":100,"Physics":99,"Maths":97} 
# students["Sanjana Kumawat"]={"Chemistry":96,"Physics":95,"Maths":94} 
# students["Bhavika Kumawat"]={"Chemistry":93,"Physics":92,"Maths":91} 
# students["Jatin Kumawat"]={"Chemistry":90,"Physics":89,"Maths":88}

# students["Mayank Kumawat"]["Maths"] = 100

# for i in students.items():
#     print(i)


# Q56

# list = [1,1,1,2,2,3,3,4,4,5,6,6,7,7,7,7,8,9,0,0,0]
# sets = set()
# flag = False
# for i in list:
#     for j in sets:
#         if(i==j):
#             flag=True
#             break
#     if(flag==False):
#         sets.add(i)
#     flag=False
# print(sets)


# Q57

# set1={1,2,3,4,5,6}
# set2={5,6,7,8,9,10}
# print(set1.union(set2))


# Q58

# set1={1,2,3,4,5,6}
# set2={5,6,7,8,9,10}
# print(set1.intersection(set2))


# Q59

# num = int(input("Enter the number ehich you want to find that it exists in set or not :"))
# set = {1,2,3,4,5,6,7,8,9,10}

# for i in set:
#     if(i==num):
#         print("Yes exixts")
#         break


# Q60

# list = [1,1,1,2,2,3,3,4,4,5,6,6,7,7,7,7,8,9,0,0,0]
# count=0
# list2 =[]
# flag=False
# for i in list:
#     for j in list2:
#         if(i==j):
#             flag=True
#             break
#     if(flag==False):
#         list2.append(i)
#     flag=False
# print(len(list2))


# Q61

# def sum(a,b):
#     return a+b
# print(sum(5,6))


# Q62

# def even_odd(num):
#     if(num%2==0):
#         return "even"
#     else:
#         return "odd"
# print(even_odd(10))


# Q63

# def fact(num):
#     if(num==1):
#         return 1
#     return num*fact(num-1)
# print(fact(5))


# Q64

# def avg(a,b,c):
#     return (a+b+c)/3
# print(avg(5,6,5))


# Q65

# def lenght(list):
#     return len(list)
# print(lenght([1,1,1,1,2,3,3,5,4,6,7,8,9,5,4,1]))


# Q66

# def maximum(list):
#     max=list[0]
#     i=1
#     while(i<len(list)):
#         if(max<list[i]):
#             max=list[i]
#         i+=1
#     return max
# print(maximum([1,1,1,1,2,3,3,5,4,6,7,8,9,5,4,1]))


# Q67

# def print_(list):
#     i=0
#     while(i<len(list)):
#         print(list[i],end="\t")
#         i+=1
# print_([1,1,1,1,2,3,3,5,4,6,7,8,9,5,4,1])


# Q68

# def convert(Dollar):
#     return Dollar*95
# print(convert(100))


# Q69

# def palidrome(str):
#     str2=""
    
#     for char in str:
#         str2=char+str2
#     if(str==str2):
#         return "Yes given String is pallidrome"
#     else:
#         return "No given String is not pallidrome"
    
# str="Mayank"
# print(palidrome(str))


# 70

# def occurance(num,list):
#     count=0
#     for i in list:
#         if(i==num):
#             count+=1
#     return count
# print(occurance(5,[1,1,1,1,2,3,3,5,4,6,7,8,9,5,4,1]))


# Q71

# def print_(num,n):
#     if(num==n):
#         print(num)
#         return
#     print(num)
#     print_(num+1,n)
# print_(1,50)


# Q72

# def print_(num):
#     if(num==1):
#         print(num)
#         return
#     print(num)
#     print_(num-1)
# print_(50)


# Q73

# def sum(num,n):
#     if(num==n):
#         return(num)
#     return +num+sum(num+1,n)
# print(sum(1,50))


# Q74

# def fact(n):
#     if(n==1):
#         return 1
#     return n*fact(n-1)
# print(fact(5))


# Q75

# def print_(list,a):
#     if(a==len(list)-1):
#         print(list[a])
#         return
#     print(list[a])
#     print_(list,a+1)
# print_([1,2,3,4,5,6,7,8,9,10],0)


# Q76

# def reverse(str,a):
#     if(a==len(str)-1):
#         return str[a]
#     str2=reverse(str,a+1)
#     str2=str2+str[a]
#     return str2
# print(reverse("Sanjana Mali",0))


# Q77

# def search(str,a,b):
#     if(a==len(str)):
#         if(str[b]!=a):
#             print("Element",a,"not found in string",str)
#         return
#     if(str[b]==a):
#         print("Element",a,"found in string",str)
#         return
#     search(str,a,b+1)

# print(search("Sanjana Mali","M",0))


# Q78

# def sum(str,a):
#     if(a==len(str)-1):
#         return int(str[a])
#     return sum(str,a+1)+int(str[a])

# print(sum("9876543210",0))


# Q79

# with open("demo.txt","w") as f:
#     f.write("My name is Mayank Kumawat\n")
#     f.write("I am 20 year old\n")
#     f.write("I doing Computer Science course in Gec Palanpur")


# Q80

# with open("demo.txt","r") as f:
#     print(f.read())


# Q81

# with open("demo.txt","a+") as f:
#     f.write("\nI love Sanjana very much\n")
#     f.write("I am Krishna paglu\n")
#     f.write("I doing python code")
#     f.seek(0)
#     print(f.read())


# Q82

# with open("demo.txt","r") as f:
#     data = f.read()
#     print(data.count("python"))


# Q83

# with open("demo.txt","r") as f:
#     bata = True
#     line=1
#     while bata :
#         bata=f.readline()
#         if("python" in bata):
#             print(line)
#             print(bata.index("python"))
#         else:
#             line+=1
        

# Q84

# with open("demo.txt","w+") as f:
#     f.write("\nI love Coding very much\n")
#     f.write("I am Krishna paglu\n")
#     f.write("I doing Java code")
#     f.seek(0)
#     data=f.read()
#     print(data)


# with open("demo.txt","w+") as f:
#     data=data.replace("Java","Python") 
#     f.write(data)
#     f.seek(0)
#     print(f.read())


# Q85

# with open("demo.txt","r") as f:
#     data =True
#     while data:
#         data = f.readline()
#         if("Python" in data):
#             print(data)


# Q86

# with open("demo.txt","r") as f:
#     data =True
#     count=0
#     while (data):
#         data = f.readline()
#         print(data,end="")
#         if(data!="None"):
#             count+=1
# print("\n",count-1)


# Q87

# with open("demo.txt","r") as f:
#     data =f.read()
#     count=0
#     for char in data:
#         count+=1
# print(count)


# Q88

# class Students:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
    
# s1 =Students("Mayank Kumawat",100)


# Q89

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#         print(self.name)
#         print(self.marks)
    
# s1 =Student("Mayank Kumawat",100)


# Q90

# class Circle:

#     def __init__(self,radius):
#         self.radius=radius

#     def area(self):
#         print(3.14*self.radius**2)
    
#     def perimeter(self):
#         print(2*3.14*self.radius)

# c1=Circle(10)
# c1.perimeter()
# c1.area()


# Q91

# class Account:

#     def __init__(self,balanced,credit,debit):
#         self.cred=credit
#         self.deb=debit
#         self.bal=balanced

#     def credit_(self):
#         self.bal-=self.cred
#         print("You credit",self.cred,"rupees from your account")

#     def debit_(self):
#         self.bal+=self.deb
#         print("You debit",self.deb,"rupees in your account")

#     def balanced_(self):
#         print("You have only",self.bal,"rupees in your bank account")

# user = Account(100000,25000,50000)
# user.credit_()
# user.debit_()
# user.balanced_()


# Q92

# class Employee:

#     def __init__(self,Salary,role,department):
#         self.Salary=Salary
#         self.role=role
#         self.department=department
    
#     def detail(self):
#         print(self.Salary)
#         print(self.role)
#         print(self.department)

# employee =Employee(100000,"Ai Engineer","Ai Department")
# #employee.detail()


# # Q93

# class Engineer(Employee):

#     def __init__(self, name, experience):
#         super().__init__(100000,"Ai Engineer","Ai Department")

# engineer = Engineer("Sanjana Kumawat","2 years")
# engineer.detail()


# Q94

# class Bank:

#     def __init__(self,account_no,password):
#         self.acc_num=account_no
#         self.__paswrd=password

#     def details(self):
#         return self.acc_num
    
#     def reset_password(self,new_pass):
#         self.__paswrd=new_pass
#         return self.__paswrd

# user = Bank(3228120000083,"I Love Sanjana")
# print(user.details())
# print(user.reset_password("Sanjana also loves me"))


# Q95

# class sum:

#     def __init__(self,real,imagi):
#         self.real=real
#         self.imagi=imagi
#         print(self.real,"i +",self.imagi,"j")

#     def __add__(self, other):
#         new_real=self.real+other.real
#         new_imagi=self.imagi+other.imagi
#         print(new_real,"i +",new_imagi,"j")

# a=sum(5,6)
# b=sum(6,7)
# a+b


# #Q96

# class Student:

#     def __init__(self,name,physics,maths,chemistry):
#         self.name=name
#         self.phy=physics
#         self.math=maths
#         self.chem=chemistry

#     def total(self):
#         return (self.phy + self.math + self.chem)
    
#     def average(self):
#         return (self.phy + self.math + self.chem)/3
    
#     def grade(self):
#         self.grade=(self.phy + self.math + self.chem)/3

#         if(self.grade>=50):
#             return ("Grade A")
#         else:
#             return("Grade B")

# stu = Student("Sanjana Mali",98,99,100)
# print(stu.total())
# print(stu.average())
# print(stu.grade())


# #Q97

# class Account:

#     def __init__(self,balanced,credit,debit):
#         self.cred=credit
#         self.deb=debit
#         self.bal=balanced

#     def credit_(self):
#         self.bal-=self.cred
#         print("You credit",self.cred,"rupees from your account")

#     def debit_(self):
#         if(self.deb>self.bal):
#             print("Your debit amount is more than youe bank balance that's why bank reject your deposit")
#             return
#         self.bal+=self.deb
#         print("You debit",self.deb,"rupees in your account")

#     def balanced_check(self):
#         print("You have only",self.bal,"rupees in your bank account")

# user = Account(100000,25000,500000)
# user.credit_()
# user.debit_()
# user.balanced_check()


# #Q98

# with open("demo.txt","w+") as f:
#     f.write("My name is Mayank Kumawat\n")
#     f.write("I am studing in Gec palanpur\n")
#     f.write("I am devotee of lord krishna\n")
#     f.write("I love Sanjana Mali very much.")

#     word=input("Enter the word which you want to examine :")
#     f.seek(0)

#     data=True
#     count=0
#     line=0
#     while data:
#         data=f.readline()
#         line+=1
#         if(word in data):
#             print("yes this line contain this word",end="  ")
#             print(line,end="  ")
#             print(data.index(word))
#             count+=1
#     print("There are total",count,"word are in file")


# #Q99

# class Product:

#     def __init__(self,name,price):
#         self.name=name
#         self.price=price
#         print("Product name =",self.name,"\t","Product price =",self.price,"\n")

#     def total_price(self,second,third,forth,fifth):
#         return self.price+second.price+third.price+forth.price+fifth.price
    
#     def expensive_product(self,second,third,forth,fifth):
#         max=self.price
#         product=self.name
#         if(max<second.price):
#             max=second.price
#             product=second.name
#         if(max<third.price):
#             max=third.price
#             product=third.name
#         if(max<forth.price):
#             max=forth.price
#             product=forth.name
#         if(max<fifth.price):
#             max=fifth.price
#             product=fifth.name
        
#         return product
    
#     def cheap_product(self,second,third,forth,fifth):
#         min=self.price
#         if(min<second.price):
#             min=second.price
#             product=second.name
#         if(min<third.price):
#             min=third.price
#             product=third.name
#         if(min<forth.price):
#             min=forth.price
#             product=forth.name
#         if(min<fifth.price):
#             min=fifth.price
#             product=fifth.name

#         return product
    
# item1 = Product("Oil",100)
# item2 = Product("Floar",200)
# item3 = Product("Ghee",300)
# item4 = Product("Dry Fruit",400)
# item5 = Product("Krishna Bhagwaan bhog Samagri",500)
# print("\n\n\n")
# print("Your total amount of all goods be:",item1.total_price(item2,item3,item4,item5),"\n")
# print("You most expensive product will be:",item1.expensive_product(item2,item3,item4,item5),"\n")
# print("You most cheapest product will be:",item1.cheap_product(item2,item3,item4,item5))


# # Q100

# class Students:

#     dictionary={}

#     def __init__(self,name,age,marks):
#         self.name=name
#         self.age=age
#         self.marks=marks

#         self.dictionary[name] = {"name =>":self.name,
#                                  "age =>":self.age,
#                                  "marks =>":self.marks}

#     def add_student(self,other):
#         self.dictionary.update(other.dictionary)

#     def search(self,other):
#         return "age =",other.age,"marks",other.marks
    
#     def update_age(self,age,other):
#         self.dictionary[other.age]=age
    
#     def update_marks(self,marks,other):
#         other.dictionary[other.marks]=marks

#     def average_grade(self,sec,third,forth,fifth):
#         self.grade=(self.marks+sec.marks+third.marks+forth.marks+fifth.marks)/5

#         if(self.grade>=90):
#             return "A"
#         if(self.grade>=80):
#             return "B"
#         if(self.grade>=70):
#             return "C"
#         if(self.grade>=60):
#             return "D"
#         if(self.grade>=50):
#             return "E"
        
#     def display(self):
#         print(self.dictionary,"\n\n")
       


# stud1 = Students("Mayank Kumawat",20,95)
# stud2 = Students("Sanjana Kumawat",21,90)
# stud3 = Students("Jatin Kumawat",22,85)
# stud4 = Students("Bhavika Kumawat",21,80)
# stud5 = Students("Naitik Kumawat",17,75)

# stud1.add_student(stud2)
# stud1.add_student(stud3)
# stud1.add_student(stud4)
# stud1.add_student(stud5)

# stud1.update_age(22,stud4)

# stud1.update_marks(100,stud2)


# print(stud1.search(stud2))
# print(stud1.search(stud3))
# print(stud1.search(stud4))
# print(stud1.search(stud5))


# print("\n","\n",stud1.average_grade(stud2,stud3,stud4,stud5),"\n\n")

# stud1.display()