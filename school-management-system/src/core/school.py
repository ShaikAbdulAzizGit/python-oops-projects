from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from models.student import Student
    from models.teacher import Teacher
    from models.course import Course
class School:
    def __init__(self,school_name,state,city):
        self._school_name=school_name
        self._state=state
        self._city=city
        self._teachers=set()
        self._students=set()
        self._courses=set()

    # Properties
    @property
    def courses_provided(self):
        courses=[course.course_name for course in self._courses]
        return courses
    @property
    def students_registered(self):
        students=[student.full_name for student in self._students]
        return students
    @property
    def teachers_registered(self):
        teachers=[teacher.full_name for teacher in self._teachers]
        return teachers
    @property
    def school_name(self):
        return self._school_name

    # Public methods

    def get_school_summary(self):
        return f'School Name: {self.school_name}\nTeachers: {self.teachers_registered}\nStudents: {self.students_registered}\nCourses: {self.courses_provided}'

    # Teacher methods
    def register_teacher(self,teacher:"Teacher"):
        valid_teacher=self._is_teacher_instance(teacher)
        if valid_teacher in self._teachers:
            raise ValueError('Teacher already registered')
        self._teachers.add(valid_teacher)
        return valid_teacher.id,valid_teacher.full_name

    def remove_teacher(self,teacher:"Teacher"):
        valid_teacher=self._is_teacher_instance(teacher)
        if valid_teacher not in self._teachers:
            raise ValueError('Teacher not registered')
        self._teachers.remove(valid_teacher)
        return valid_teacher.id,valid_teacher.full_name
    
    def get_teacher_by_id(self,id):
        for teacher in self._teachers:
            if teacher.id==id:
                return teacher
        raise ValueError(f'Teacher not found with id {id}')    
               
    def get_teacher_by_name(self,full_name):
        for teacher in self._teachers:
            if teacher.full_name==full_name:
                return teacher
        raise ValueError(f'Teacher not found with full name {full_name}')           

    
    # Student methods
    def register_student(self,student:"Student"):
        valid_student=self._is_student_instance(student)
        if valid_student in self._students:
            raise ValueError('Student already registered')
        self._students.add(valid_student)
        return valid_student.id,valid_student.full_name
    def remove_student(self,student:"Student"):
        valid_student=self._is_student_instance(student)
        if valid_student not in self._students:
            raise ValueError('Student not registered')
        self._students.remove(valid_student)
        return valid_student.id,valid_student.full_name

    def get_student_by_id(self,id):
        for student in self._students:
            if student.id==id:
                return student
        raise ValueError(f'Student not found with id {id}')
    def get_student_by_name(self,full_name):
        for student in self._students:
            if student.full_name==full_name:
                return student     
        raise ValueError(f'Student not found with full name {full_name}')
    # Course methods
    def register_course(self,course:"Course"):
        valid_course=self._is_course_instance(course)
        if valid_course in self._courses:
            raise ValueError('course already registered')
        self._courses.add(valid_course)
        return valid_course.id,valid_course.course_name
    def remove_course(self,course:"Course"):
        valid_course=self._is_course_instance(course)
        if valid_course not in self._courses:
            raise ValueError('course not registered')
        self._courses.remove(valid_course)
        return valid_course.id,valid_course.course_name
    def get_course_by_id(self,id):
        for course in self._courses:
            if course.id == id:
                return course
        raise ValueError(f'Course not found with id {id}')
    def get_course_by_name(self,course_name):
        for course in self._courses:
            if course.course_name == course_name:
                return course
        raise ValueError(f'Course not found with name {course_name}')
        


    # Course management
    def assign_teacher_to_course(self,teacher_id,course_id):
        teacher_id=self._validate_teacher_id(teacher_id)
        course_id=self._validate_course_id(course_id)
        valid_teacher=self.get_teacher_by_id(teacher_id)
        valid_course=self.get_course_by_id(course_id)
        if valid_teacher not in self._teachers:
            raise ValueError(f'{valid_teacher.full_name} not registered')
        if valid_course not in self._courses:
            raise ValueError(f'{valid_course.course_name} not registered')
        # valid_teacher.assign_course(valid_course)
        valid_course.assign_teacher(valid_teacher)
        return valid_teacher.full_name,valid_course.course_name

    def remove_teacher_from_course(self,course_id):
        course_id=self._validate_course_id(course_id)
        valid_course=self.get_course_by_id(course_id)
        if valid_course not in self._courses:
            raise ValueError(f'{valid_course.course_name} not registered')
        if not valid_course.instructor:
            raise ValueError('Teacher not assigned yet')
        instructor=valid_course.instructor
        valid_course.drop_teacher()
        return instructor,valid_course.course_name


    def update_teacher_from_course(self,teacher_id,course_id):
        teacher_id=self._validate_teacher_id(teacher_id)
        course_id=self._validate_course_id(course_id)
        valid_teacher=self.get_teacher_by_id(teacher_id)
        valid_course=self.get_course_by_id(course_id)
        if valid_teacher not in self._teachers:
            raise ValueError(f'{valid_teacher.full_name} not registered')
        if valid_course not in self._courses:
            raise ValueError(f'{valid_course.course_name} not registered')
        if not valid_course.instructor:
            raise ValueError('Teacher not assigned yet')
        # valid_teacher.assign_course(valid_course)
        valid_course.update_teacher(valid_teacher)
        return valid_teacher.full_name,valid_course.course_name


    def assign_student_to_course(self,student_id,course_id):
        student_id=self._validate_student_id(student_id)
        course_id=self._validate_course_id(course_id)
        valid_student=self.get_student_by_id(student_id)
        valid_course=self.get_course_by_id(course_id)
        if valid_student not in self._students:
            raise ValueError(f'{valid_student.full_name} not registered')
        if valid_course not in self._courses:
            raise ValueError(f'{valid_course.course_name} not registered')
        valid_course.enroll_student(valid_student)
        return valid_student.full_name,valid_course.course_name
    def remove_student_from_course(self,student_id,course_id):
        student_id=self._validate_student_id(student_id)
        course_id=self._validate_course_id(course_id)
        valid_student=self.get_student_by_id(student_id)
        valid_course=self.get_course_by_id(course_id)
        if valid_student not in self._students:
            raise ValueError(f'{valid_student.full_name} not registered')
        if valid_course not in self._courses:
            raise ValueError(f'{valid_course.course_name} not registered')
        valid_course.drop_student(valid_student)
        return valid_student.full_name,valid_course.course_name


    # Validation methods
    def _is_teacher_instance(self,teacher):
        from models.teacher import Teacher
        if not isinstance(teacher,Teacher):
            raise TypeError('Expected an instance of the Teacher class')
        return teacher
    def _is_student_instance(self,student):
        from models.student import Student
        if not isinstance(student,Student):
            raise TypeError('Expected an instance of the Student class')
        return student
    def _is_course_instance(self,course):
        from models.course import Course
        if not isinstance(course,Course):
            raise TypeError('Expected an instance of Course class')
        return course
    def _validate_course_id(self,course_id):
        if not course_id.startswith('CRS'):
            raise ValueError('course id must starts with CRS')
        if not course_id or not len(course_id)>=4:
            raise ValueError('Course id must contain atleast 4 characters')
        return course_id
    def _validate_student_id(self,student_id):
        if not student_id.startswith('STU'):
            raise ValueError('Student id must starts with STU')
        if not student_id or not len(student_id)>=7:
            raise ValueError('Student id must contain atleast 7 characters')
        return student_id
    def _validate_teacher_id(self,teacher_id):
        if not teacher_id.startswith('TCH'):
            raise ValueError('Teacher id must starts with TCH')
        if not teacher_id or not len(teacher_id)>=7:
            raise ValueError('Teacher id must contain atleast 7 characters')
        return teacher_id

