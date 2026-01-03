n=int(input("Enter the number of students:"))
d={}
for i in range(n):
    name=input("Enter the student name:")
    marks=input("Enter the student marks:")
    d[marks]=marks
while True:
    name=input("Enter student Name to get Marks:")
    marks=d.get(name,-1)
    if marks==-1:
        print("Student not found")
    else:
        print("The Marks of",name,"are",marks)
    option=input("do you want to find another studen marks[Yes|No]")
    if option=="No":
        break
print("Thanks for using our application")    
              
              
               
    
