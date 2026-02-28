from models.student import Student
from models.teacher import Teacher
from models.course import Course
from core.school import School

def run_cli():
    print('Welcome to school management system')
    school_name=input('School name : ').strip()
    state=input('State : ').strip()
    city=input('city : ').strip()

    if not school_name or not state or not city:
        raise ValueError('School details must not be empty ')
    
    school:School=School(school_name,state,city)
    while True:
        print('<<----------------------------------------------------->>')
        print('1. Student\n\n2. Teacher\n\n3. Course')
        print('<<----------------------------------------------------->>')
        user_input=input('Please select the category for performing operations ').strip()
        if not user_input.isdigit():
            # raise ValueError('User input must contain only numbers')
            print('User input must contain only number')
            continue

        student_operations_list='''
-----------------------------------------------------
1. Register Student

2. Remove Student

3. get student id

4. Show Enrolled Courses

5. Enroll student in course

6. drop student from course
-----------------------------------------------------
'''
        teacher_operations_list='''
-----------------------------------------------------
1. Register teacher

2. Remove teacher

3. get teacher id

4. Show Assigned Courses

5. Assign course

6. drop teacher from course

7. Update teacher for course
-----------------------------------------------------
'''
        course_operations_list='''
-----------------------------------------------------
1. Add course

2. Remove course

3. get course id

4. get course details
-----------------------------------------------------
'''
        try:
            match user_input:
                case '1':
                    while True:
                        print(student_operations_list)
                        user_choice=input('Please select your chioce or b for main menu: ').strip()
                        if user_choice.lower()=='b':
                            break
                        if not user_choice.isdigit():
                            print('User choice must be a number')
                            continue
                        match user_choice:
                            case '1':
                                print('Please enter the required student details ')
                                first_name=input('First name : ').strip()
                                last_name=input('Last name : ').strip()
                                contact_number=input('Contact number : ').strip()
                                email_address=input('Email Adress : ').strip()
                                roll_number=input('Roll number: ').strip()
                                student=Student(first_name,last_name,contact_number,email_address,roll_number)
                                student_id,student_name=school.register_student(student)
                                print('\n\n*************************************')
                                print(f'Student id :{student_id}\nStudent name:{student_name}\nSuccessfully Registered')
                                print('*************************************\n\n')
                                
                            case '2':
                                student_id=input('Enter student id :').strip()
                                student=school.get_student_by_id(student_id)
                                student_id,student_name=school.remove_student(student)
                                print('\n\n*************************************')
                                print(f'Student id :{student_id}\nStudent name:{student_name}\nSuccessfully Removed')
                                print('*************************************\n\n')
                                
                            case '3':
                                student_name=input('Enter student full name :').strip()
                                if not student_name:
                                    print('Student name must not be empty')
                                    continue
                                student_id=school.get_student_by_name(student_name).id
                                print('\n\n*************************************')
                                print(f'Student id for {student_name} : {student_id}')             
                                print('*************************************\n\n')
                                               
                            case '4':
                                student_id=input('Enter student id :').strip()
                                enrolled_courses=school.get_student_by_id(student_id).courses_enrolled
                                print('\n\n*************************************')
                                print(enrolled_courses)             
                                print('*************************************\n\n')
                                               
                            case '5':
                                student_id=input('Enter student id :').strip()
                                course_id=input('Enter course id : ').strip()
                                student_name,course_name=school.assign_student_to_course(student_id,course_id) 
                                print('\n\n*************************************')
                                print(f'{student_name} successfully enrolled in {course_name}')
                                print('*************************************\n\n')        
                                               
                            case '6':
                                student_id=input('Enter student id :').strip()
                                course_id=input('Enter course id : ').strip()
                                student_name,course_name=school.remove_student_from_course(student_id,course_id)   
                                print('\n\n*************************************')
                                print(f'{student_name} successfully removed from {course_name}')
                                print('*************************************\n\n')     
                                                  
                            case _:
                                print('Unexpected user choice')



                case '2':
                    while True:
                        print(teacher_operations_list)
                        user_choice=input('Please select your chioce or b for main menu: ').strip()
                        if user_choice.lower()=='b':
                            break
                        if not user_choice.isdigit():
                            print('User choice must be a number')
                            continue
                        match user_choice:
                            case '1':
                                    print('Please enter the required Teacher details ')
                                    first_name=input('First name : ').strip()
                                    last_name=input('Last name : ').strip()
                                    contact_number=input('Contact number : ').strip()
                                    email_address=input('Email Adress : ').strip()
                                    department=input('Department : ').strip()
                                    teacher=Teacher(first_name,last_name,contact_number,email_address,department)
                                    teacher_id,teacher_name=school.register_teacher(teacher)
                                    print('\n\n*************************************')
                                    print(f'Teacher id :{teacher_id}\nStudent name:{teacher_name}\nSuccessfully Registered')
                                    print('*************************************\n\n')
                                    
                            case '2':
                                teacher_id=input('Enter teacher id :').strip()
                                teacher=school.get_teacher_by_id(teacher_id)
                                teacher_id,teacher_name=school.remove_teacher(teacher)
                                print('\n\n*************************************')
                                print(f'Teacher id :{teacher_id}\nStudent name:{teacher_name}\nSuccessfully Removed')
                                print('*************************************\n\n')
                                
                            case '3':
                                teacher_name=input('Enter teacher full name :').strip()
                                if not teacher_name:
                                    print('Teacher name must not be empty')
                                    continue
                                teacher_id=school.get_teacher_by_name(teacher_name).id
                                print('\n\n*************************************')
                                print(f'Teacher id for {teacher_name} : {teacher_id}')             
                                print('*************************************\n\n')
                                
                            case '4':
                                teacher_id=input('Enter teacher id :').strip()
                                assigned_courses=school.get_teacher_by_id(teacher_id).assigned_courses
                                print('\n\n*************************************')
                                print(assigned_courses) 
                                print('*************************************\n\n')
                                
                            case '5':
                                teacher_id=input('Enter teacher id :').strip()
                                course_id=input('Enter course id :').strip() 
                                teacher_name,course_name=school.assign_teacher_to_course(teacher_id,course_id)
                                print('\n\n*************************************')
                                print(f'{teacher_name} successfully assigned to the {course_name}')
                                print('*************************************\n\n')
                                
                            case '6':
                                course_id=input('Enter course id :').strip() 
                                teacher_name,course_name=school.remove_teacher_from_course(course_id)
                                print('\n\n*************************************')
                                print(f'{teacher_name} successfully Removed from {course_name}')
                                print('*************************************\n\n')
                                
                            case '7':
                                teacher_id=input('Enter teacher id :').strip()
                                course_id=input('Enter course id :').strip() 
                                teacher_name,course_name=school.update_teacher_from_course(teacher_id,course_id)
                                print('\n\n*************************************')
                                print(f'{teacher_name} successfully Updated as Instructor for {course_name}')
                                print('*************************************\n\n')
                                
                            case _:
                                print('Unexpected user choice ')
                        
                        
                case '3':
                    while True:
                        print(course_operations_list)
                        user_choice=input('Please select your chioce or b for main menu: ').strip()
                        if user_choice.lower()=='b':
                            break
                        if not user_choice.isdigit():
                            print('User choice must be a number')
                            continue
                        match user_choice:
                            case '1':
                                print('Please enter the required Course details ')
                                course_name=input('Course name').strip()
                                course=Course(course_name)
                                course_id,course_name=school.register_course(course)
                                print('\n\n*************************************')
                                print(f'Course id :{course_id}\nCourse name:{course_name}\nSuccessfully Added')
                                print('*************************************\n\n')
                                
                            case '2':
                                course_id=input('Enter course id :').strip()
                                course=school.get_course_by_id(course_id)
                                course_id,course_name=school.remove_course(course)
                                print('\n\n*************************************')
                                print(f'Course id :{course_id}\nCourse name:{course_name}\nSuccessfully Removed')
                                print('*************************************\n\n')
                                
                            case '3':
                                course_name=input('Enter course name :').strip()
                                if not course_name:
                                    print('Course name must not be empty')
                                    continue
                                course_id=school.get_course_by_name(course_name).id
                                print('\n\n*************************************')
                                print(f'Course id for {course_name} : {course_id}')             
                                print('*************************************\n\n')                               
                                
                            case '4':
                                course_id=input('Enter course id :').strip()
                                course_details=school.get_course_by_id(course_id).course_details
                                print('\n\n*************************************')
                                print(course_details) 
                                print('*************************************\n\n')
                                
                            case _:
                                print('Unexpected user choice ')
                        
                case _:
                    print('Unexpected input please try again')
                    continue
        except Exception as e:
            print('---------> ',e)


 

