from models.person import Person

class Student(Person):
    _id_counter=1

    @classmethod
    def _generate_id(cls):
        generated_id=f'STU{cls._id_counter:04d}'
        cls._id_counter+=1
        return generated_id

    def __init__(self, first_name, last_name, contact_number, email_address,_roll_number):
        self._student_id=self._generate_id()
        super().__init__(self._student_id, first_name, last_name, contact_number, email_address)
        self._roll_number=self._validate_roll_number(_roll_number)
        self.__courses_enrolled=set()


    #Properties
    @property
    def id(self):
        return self._student_id
    @property
    def roll_number(self):
        return self._roll_number
    @property
    def courses_enrolled(self):
        all_courses=[course.course_name for course in self.__courses_enrolled]
        return all_courses  
    @property
    def role_description(self):
        return f'{self.full_name} is a student'
    

    #Public Methods
    def enroll_course(self,course):
        valid_course=self._is_course_instance(course)
        if valid_course in self.__courses_enrolled:
            raise ValueError('Course already enrolled')
        self.__courses_enrolled.add(valid_course)
    def remove_course(self,course):
        valid_course=self._is_course_instance(course)
        if valid_course not in self.__courses_enrolled:
            raise ValueError('Course not yet enrolled')
        self.__courses_enrolled.remove(valid_course)


    #Validation methods
    def _validate_roll_number(self,_roll_number):
        total_students=150
        if not _roll_number or not _roll_number.isdigit():
            raise ValueError('Roll number must contain only numbers')
        if int(_roll_number)>total_students:
            raise ValueError('Invalid Roll number')
        return _roll_number
    def _is_course_instance(self,course):
        from models.course import Course
        if not isinstance(course,Course):
            raise TypeError('Expected an instance of Course class')
        return course