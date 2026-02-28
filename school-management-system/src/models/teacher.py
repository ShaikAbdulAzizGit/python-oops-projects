from models.person import Person

class Teacher(Person):
    _id_counter=1

    @classmethod
    def _generate_id(cls):
        generated_id=f'TCH{cls._id_counter:04d}'
        cls._id_counter+=1
        return generated_id
    
    def __init__(self, first_name, last_name, contact_number, email_address,department):
        self._teacher_id=self._generate_id()
        super().__init__(self._teacher_id, first_name, last_name, contact_number, email_address)
        self._department=department
        self.__assigned_courses=set()


    #Properties
    @property
    def id(self):
        return self._teacher_id
    @property
    def assigned_courses(self):
        all_courses=[course.course_name for course in self.__assigned_courses]
        return all_courses 
    @property
    def role_description(self):
        return f'{self.full_name} is a Teacher'
    

    # Public methods
    def assign_course(self,course):
        valid_course=self._is_course_instance(course)
        if valid_course in self.__assigned_courses:
            raise ValueError('Course already assigned')
        self.__assigned_courses.add(valid_course)

    def remove_course(self,course):
        valid_course=self._is_course_instance(course)
        if valid_course not in self.__assigned_courses:
            raise ValueError('Course not assigned Yet')
        self.__assigned_courses.remove(valid_course)
    

    # Validaiton methods
    def _is_course_instance(self,course):
        from models.course import Course
        if not isinstance(course,Course):
            raise TypeError('Expected an instance of Course class')
        return course
    
