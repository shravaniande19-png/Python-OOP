class New:
  x=10 # dat member inside the class
  def display(self):
     print('hello python')

obj =New()
obj.display
print(obj.x)


#constructor
class NewClass:
    def _init_(self):# construtor always call first
       print("constructor always execute first")
    def show(self):# it represent current properties #self
       print('welcome to class level programming')

obj =NewClass()
obj.show()
obj1=NewClass



class Hod:
   def _init_(self,name, mobile_no, email_id):
      self.name =name
      self.email =email_id
      self.mobileno=mobile_no

def show(self):
   print('name =',self.name)
   print('email=',self.email)
   print('rollno=',self.mobileno)

   obj =Hod('arjun',2345677,'abc@gmail.com')
   obj.show()


#instance variable is object dependent 
#create seperate memory for each object 

class New:
   def _init_(self):
      self.a=10

obj1 =New()
obj2 =New()
obj3 =New()
obj1.a=20
print(obj1.a)
print(obj2.a)
print(obj3.a)


#static variable. # static variable does not depend on the object .create sigle memory for single variable
class New:
 a=10

def _init_(self):
   self.name="prashant"
obj1 =New()
obj2 =New()
obj3=New()
New.a=50. 


#instant and static variable
class college:
   collegename="modern college" #static variable(1memory)
   def _init_(self):
      self.studentname = "shravani" #instance variable(3memory)


principal =college() #object creation
teacher   =college()
accountant=college()
print("principal=",principal.collegename,"....",principal.studentname)
print("teacher=",teacher.collegename,"....",teacher.studentname)
print("accountant=",accountant.collegename,"....",accountant.studentname)
college.collegename="HBD" 
principal.studentname="madhura"
print("principal=",principal.collegename,"|",principal.studentname)
print("teacher=",teacher.collegename,"|",teacher.studentname)
print("accountant=",accountant.collegename,"|",accountant.studentname)



##static method
class student:
    #by using class name we can access static method
    @staticmethod #decorator
    def get_personal_detail(firstname,lastname):
      print("your personal detail=",firstname,lastname)

    @staticmethod
    def contact_detail(mobile_no,rollno):
       print("your contact detail=",mobile_no,rollno)

student.get_personal_detail("prashant","jha")
student.contact_detail(543567887,1001)


#declaring instance variable outside a class by using object 
class Student:
    def _init__(self): #constructor
       self.s_name = "prashant"
       self.s_rollno =101   #declaring a instance var inside a 

    def getdata(self):
       self.s_mb=234567889  #declaring a oinstance var inside a

obj =Student()
obj.getdata()
del obj.s_mb
obj.s_branch ="css"  # adding instance variable by using object
print(obj.__dict__)

#WAP to return multiple values at a time
def arithmatic(val_1,val_2):#called function
   add = val_1+val_2
   sub = val_1-val_2
   mul = val_1*val_2
   div = val_1/val_2
   return add,sub,mul,div

val_1 =int(input("enter value 1:" ))
val_2 =int(input("enter value 2:" ))
result=arithmatic(val_1,val_2) #calling function
print("arithmatic=",result)


#Positional argument
def information(firstName, lastName):
   print("first name=",firstName)
   print("last name=",lastName)
information("prashant","jha") #positional argument


#keyword argument
firstName = 'prashant'
lastName  = 'jha'
information(firstName,lastName) #keyword argument

# how many times of argument we pass in function call it will execute that many times
#default argument
def cityName(city='nashik'):
   print(city)

cityName('mumbai')
cityName('pune')
cityName()

# variable length argument /variable number of argument
def cityNames(*name):# ready to assecc all argument
   print(name)

cityNames('pune','Nagpur','nashik','goya') 


#Wap to enter day name and chek it is weekend or working day:


day=input("enter day name:")
if day=="sunday" or day=="saturday" or day=="SUNDAY" or day=="SATURDAY":
   print("weekend")
else:
   print('working day')

print(5/2)


Amount =int(input("please enter amount for withdraw:"))
print("100 notes=",Amount//100)
print("50 notes ", (Amount%100)//50)
print("20 notes ", ((Amount%100)%50)//20)
print("10 notes ", (((Amount%100)%50)%20)//10)
print("5 notes ", ((((Amount%100)%50)%20)%10)//5)
print("2 notes ", (((((Amount%100)%50)%20)%10)%5)//2)
print("1 notes ", ((((((Amount%100)%50)%20)%10)%5)%2)//1)  

s= "Python is a High level programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())


 #WAP to accept any one char and check that entered char is upper case, lower case, digit, special symbol and acc to that disply proper msg
 
input=input("enter a char:")




#check for Anagram using count function
str1 = "listen"
str2 = "silent"

str1 = str1.lower()
str2 = str2.lower()

if len(str1) == len(str2):
    for ch in str1:
        if str1.count(ch) != str2.count(ch):
            print("Not Anagrams")
            break
    else:
        print("Anagrams")
else:
    print("Not Anagrams")




