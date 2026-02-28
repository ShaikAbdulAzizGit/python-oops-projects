from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.student import Student
    from models.teacher import Teacher


class Course:
    _id_counter=1
    @classmethod
    def _generate_id(cls):
        generated_id=f'CRS{cls._id_counter:02d}'
        cls._id_counter+=1
        return generated_id
    
    def __init__(self,course_name):
        self._course_id=self._generate_id()
        self._course_name=self._validate_course_name(course_name)
        self._teacher_assigned=None
        self.__enrolled_students=set()
        

    # Properties
    @property
    def course_details(self):
        if not self._teacher_assigned:
            instructor=None
        else:
            instructor=self._teacher_assigned.full_name
        students=[student.full_name for student in self.__enrolled_students]

        return f'Courses id : {self._course_id}\nCourse Name:{self._course_name}\nCourse Instructor: {instructor}\nStudents:{students}'
    @property
    def course_name(self):
        return self._course_name
    @property
    def id(self):
        return self._course_id
    @property
    def instructor(self):
        return self._teacher_assigned
    

    #Public methods
    def enroll_student(self,student:"Student"):
        valid_student=self._is_student_instance(student)
        if valid_student in self.__enrolled_students:
            raise ValueError(f'{student.full_name} already enrolled in the course')
        self.__enrolled_students.add(valid_student)
        student.enroll_course(self)
    def drop_student(self,student:"Student"):
        valid_student=self._is_student_instance(student)
        if not valid_student in self.__enrolled_students:
            raise ValueError(f'{student.full_name} was not enrolled in the course yet')
        self.__enrolled_students.remove(valid_student)
        student.remove_course(self)
    def assign_teacher(self,teacher:"Teacher"):
        if self._teacher_assigned:
            raise ValueError(f'{self._teacher_assigned.full_name} already assigned')
        valid_teacher=self._is_teacher_instance(teacher)
        self._teacher_assigned=valid_teacher
        teacher.assign_course(self)
    def update_teacher(self,new_teacher:"Teacher"):
        if not self._teacher_assigned:
            raise ValueError(f'Teacher not assigned yet')
        valid_teacher=self._is_teacher_instance(new_teacher)
        self._teacher_assigned.remove_course(self)
        self._teacher_assigned=valid_teacher
        self._teacher_assigned.assign_course(self)
    def drop_teacher(self):
        if not self._teacher_assigned:
            raise ValueError('Teacher not assigned yet')
        self._teacher_assigned.remove_course(self)
        self._teacher_assigned=None
        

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
    def _validate_course_name(self,name):
        if not name or any(char.isdigit() for char in name):
            raise ValueError(f'{name} must contain only letters without digits and extra spaces')
        return name.strip().title()
    