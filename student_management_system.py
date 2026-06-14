import json
class Student:
    def __init__(self,name,age,cnic_bayform,registration_number,mobile_number,previous_school_grades,total_days,present_days):
        self.name = name
        self.age = age
        self.cnic_bayform = cnic_bayform
        self.registration_number = registration_number
        self.mobile_number = mobile_number
        self.previous_school_grades = previous_school_grades
        self.total_days = total_days
        self.present_days = present_days
    def attendence_percentage(self):
        if self.total_days == 0:
            print("TOTAL DAYS CAN NOT BE ZERO")
            return 0
        if self.present_days == 0:
            print("YOU ARE NOT ELIGIBLE")
            return 0
        eligibility = (self.present_days*100)/(self.total_days)
        return round(eligibility,2)
    def __str__(self):
    	return (f"Name: {self.name}\n"
            f"Age: {self.age}\n"
            f"CNIC: {self.cnic_bayform}\n"
            f"Registration Number: {self.registration_number}\n"
			f"Mobile Number: {self.mobile_number}\n"
			f"Previous School Grades:{self.previous_school_grades}\n"
			f"Total Days:{self.total_days}\n"
			f"Present Days:{self.present_days}\n")
            
class StudentManager:
    def __init__(self):
        self.students = []
    def add_student(self,student):
        for existing_student in self.students:
            if existing_student.registration_number == student.registration_number:
                print("ALREADY EXISTS")
                break
        else:
            self.students.append(student)
    def view_all_students(self):
        if not self.students:
            print("NO STUDENT...")
        else:
            for student in self.students:
                print(student)
    def search_student(self,registration_number):
        for student in self.students:
                if student.registration_number == registration_number:
                    print(student)
                    return student
        else:
            print("NO MATCH FOUND")
    
    def delete_student(self,registration_number):
        for student in self.students:
            if student.registration_number == registration_number:
                self.students.remove(student)
                print("STUDENT INFO HAS BEEN DELETED SUCCESSSFULLY")
                break
        else:
            print("NO MATCH FOUND")
    def update_student(self, registration_number,field_name,new_value):
        for student in self.students:
            if student.registration_number == registration_number:
                setattr(student,field_name,new_value)
                print("UPDATED SUCCESSFULLY")
                break
        else:
            print("NO MATCH FOUND")
    def attendence_report(self):
    	for student in self.students:
            percentage = student.attendence_percentage()
            if  percentage >=75:
                print ("YOU ARE ELIGIBLE")
                print(student,"\n",percentage)
            else:
                print("NOT ELIGIBLE")
                print(student,"\n",percentage)
        
    def save_to_file(self):
        data = []
        for student in self.students:
            data.append(student.__dict__)   
        with open("student.json","w") as file:
            json.dump(data,file)
    def load_from_file(self):
        try:
            with open("student.json","r")as file:
                data = json.load(file)
                for d in data:
                    s = Student(**d)
                    self.students.append(s)
        except FileNotFoundError:
            print("NO FILE FOUND")



Manager = StudentManager()
Manager.load_from_file()
while True:
    print("main----menu")
    print("1-add_student")
    print("2-search_student")
    print("3-delete_student")
    print("4-update_student")
    print("5-view_all_students")
    print("6-attendence-percentage")
    print("7-attendence_report")
    print("0-Exit")
    choice = int(input("ENTER YOUR CHOICE:"))
    if choice == 0:
        print("HAVE A NICE DAY BYE...")
        Manager.save_to_file()
        break
    elif choice == 1:
        name = input("ENTER NAME: ")
        while True:
            try:
                age = int(input("ENTER AGE: "))
                if age <=0:
                    print("AGE CAN NOT BE ZERO OR LESS THAN ZERO")
                else:
                    break
            except ValueError:
                print("AGE CAN NOT BE STRING")
        while True:
            try:
                cnic_bayform = int(input("ENTER CNIC OR BAYFORM: "))
                break
            except ValueError:
                print("CNIC OR BAYFORM NUMBER CAN NOT BE STRING")
        while True:
            try:
                registration_number = int(input("ENTER REGISTRATION NUMBER: "))
                break
            except ValueError:
                print("REGISTRATION NUMBER CAN NOT BE STRING")
        mobile_number = input("ENTER MOBILE NUMBER: ")
        previous_school_grades = input("ENTER GRADES: ")
        while True:
            try:
                total_days = int(input("ENTER TOTAL DAYS: "))
                if total_days <=0:
                    print("TOTAL DAYS CAN NOT BE ZERO OR LESS THAN ZERO")
                else:
                    break
            except ValueError:
                print("TOTAL DAYS CAN NOT BE STRING")
        while True:
            try:
                present_days = int(input("ENTER PRESENT DAYS: "))
                if present_days <=0:
                    print("PRESENT DAYS CAN NOT BE ZERO OR LESS THAN ZERO")
                else:
                    break
            except ValueError:
                print("PRESENT DAYS CAN NOT BE STRING")
        new_student = Student(name,age,cnic_bayform,registration_number,mobile_number,previous_school_grades,total_days,present_days)
        Manager.add_student(new_student)

    elif choice == 2:
        name_input = input("ENTER NAME: ")
        found = None
        for student in Manager.students:
            if student.name == name_input:
                found = student
                break
        if found:
            print(found)
        else:
            print("NAME NOT FOUND - ENTER REGISTRATION NUMBER:")
            registration_number = int(input("ENTER REGISTRATION NUMBER: "))
            Manager.search_student(registration_number)

    elif choice == 3:
        registration_number = int(input("ENTER REGISTRATION NUMBER: "))
        Manager.delete_student(registration_number)      

    elif choice == 4:
        registration_number = int(input("ENTER REGISTRATION NUMBER: "))
        field_name = input("ENTER FIELD: ")
        new_value = input("ENTER NEW VALUE: ")
        Manager.update_student(registration_number,field_name,new_value)
    elif choice == 5:
        Manager.view_all_students() 

    elif choice == 6:
        registration_number = int(input("ENTER REGISTRATION NUMBER: "))
        S1 = Manager.search_student(registration_number)
        if S1:
            percentage = S1.attendence_percentage()
            print(percentage)
            if percentage >=75:
                print("YOU ARE ELIGIBLE FOR EXAMS")
            else:
                print("YOU ARE NOT ELIGIBLE FOR EXAMS")
    elif choice == 7:
        Manager.attendence_report()            