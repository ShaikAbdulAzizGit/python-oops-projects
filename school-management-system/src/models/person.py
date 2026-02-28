class Person:
    all_emails=set()
    all_contact_numbers=set()
    def __init__(self,person_id,first_name,last_name,contact_number,email_address):
        self._person_id=person_id
        self._first_name=self._validate_name(first_name)
        self._last_name=self._validate_name(last_name)
        self.__contact_number=self._validate_contact_number(contact_number)
        self.__email_address=self._validate_email(email_address)


    #Properties
    @property
    def id(self):
        return self._person_id
    @property
    def full_name(self):
        return self._first_name+' '+self._last_name
    @property
    def contact_info(self):
        return f'Contact number:{self.__contact_number}\nEmail Address:{self.__email_address}'
    @property
    def role_description(self):
        return f'{self.full_name} has an undefined role'
    

    #Public Methods
    def update_contact_info(self,new__contact_number,new_email_address):
        self.new_contact_number=self._validate_contact_number(new__contact_number)
        self.new_email_address=self._validate_email(new_email_address)
        self.all_contact_numbers.remove(self.__contact_number)
        self.all_emails.remove(self.__email_address)
        self.all_contact_numbers.add(new__contact_number)
        self.all_emails.add(new_email_address)
        self.__contact_number=self.new_contact_number
        self.__email_address=self.new_email_address


    #Validation Methods
    def _validate_name(self,name):
        if not name or not name.strip().isalpha():
            raise ValueError(f'{name} must contain only letters without digits and extra spaces')
        return name.strip().title()
    def _validate_contact_number(self,phone):
        if not phone.isdigit() or len(phone)!=10:
            raise ValueError('Invalid phone number')
        if phone in Person.all_contact_numbers:
            raise ValueError('Account alreay exist with same phone number')
        Person.all_contact_numbers.add(phone)
        return phone
    def _validate_email(self,email_address):
        if '@' not in email_address:
            raise ValueError('Invalid Email address')
        if email_address in Person.all_emails:
            raise ValueError('Account already exist with same email')
        Person.all_emails.add(email_address)
        return email_address
    