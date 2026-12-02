#WEB PORTAL FOR STUDENTS

#FEATURES IF THIS PROJECT
#1.Teacher and student login
#2.Teacher has to enter the marks
#3.students has to view the along with the grade and percentage
#4.if the students want he has to get time table

class Teacher() :
    def __init__(self) :
        teacher_info={}
        teach_id=input("enter the teacher_id:")
        if teach_id in tecaher_info :
            while True :
                password=input("enter the password:")
                if password==teacher_info[teach_id]["password"] :
                    print("login successfull")
                    break
                else :
                    print("try again")
            subject=input("enter the subject name:")
            while True :
                
                
        
