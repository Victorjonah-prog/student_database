students_db = {}
print(students_db)
student_id = 1
def start():
	while True:
		print('''
		1. add student
		2. delete student
		3. update student record
		4. get a student by id
		5. display all students
		6. search students by name
		7. count students
		8. filter by age
		''')
		user_choice = int(input("enter choice:\n"))
		if user_choice < 1 or user_choice > 8:
			print("invalid choice try again")
		if user_choice == 1:
			add_students()
		elif user_choice == 2:
			delete_student()
		elif user_choice == 3:
			update_student()
		elif user_choice == 4:
			get_student()
		elif user_choice == 5:
			display_students()
		elif user_choice == 6:
			search_student()
		elif user_choice == 7:
			count_student()	
		elif user_choice == 8:
			filter_by_age()						


def add_students():
	name = input("enter student name:\n")
	age = int(input("enter student age:\n"))
	department = input("enter student department:\n")
	key = len(students_db) + 1
	students_db[key] = {"name":name,"age":age,"department":department}
	print(students_db)

def delete_student():
	student_id = int(input("enter student id:\n"))
	if student_id in students_db:
		del students_db[student_id]
		print(f"student id {student_id} deleted successfully")
	else:
		print("id not found")	

def update_student():
	print(''' 
	      1. update name
	      2. update age 
	      3. update department
	''')
	command = int(input("enter command:\n"))
	if command < 1 or command > 3:
		print("invalid command")
	if command == 1:
		student_id = int(input("enter student id to update:\n"))
		if student_id not in students_db:
			print("id not found")
		if student_id in students_db:
			name = input("enter new name:\n")
			students_db[student_id]["name"] = name
			print(students_db)

	if command == 2:
		student_id = int(input("enter student id to update:\n"))
		if student_id in students_db:
			age = int(input("enter new age:\n"))
			students_db[student_id]["age"] =  age
			print(students_db)

	if command == 3:
		student_id = int(input("enter student id to update:\n"))
		if student_id in students_db:
			department = input("enter new department:\n")
			students_db[student_id]["department"] = department
			print(students_db)
		else:
			print("id not found")
def get_student():
	student_id = int(input("enter student id:\n"))
	if student_id in students_db:
		student = students_db[student_id]
		print(f"{student['name']} {student['age']} {student['department']}")
	else:
		print("id not found")		

def display_students():
	print(students_db)

def search_student():
	search = input("enter student name:\n")
	for student_id in students_db:
		if search in students_db[student_id]["name"]:
			print(f"{students_db[student_id]["name"]},{students_db[student_id]["age"]},{students_db[student_id]["department"]}")
			found = True
			
			#print(students_db[student_id]["name"])
			#print(students_db[student_id]["age"])
	if not found:
		print(" name not found try again")
def count_student():
	print(len(students_db))		
				

def filter_by_age():
	limit = int(input("enter minimum age:\n"))
	found = False
	if limit < 0:
		print("invalid limit")
	for student_id in students_db:
		if limit < students_db[student_id]["age"]:
			print(f"{students_db[student_id]["name"]},{students_db[student_id]["age"]},{students_db[student_id]["department"]}")
			found = True
		if not found:
			print("limit not found")
			break		


















start()


