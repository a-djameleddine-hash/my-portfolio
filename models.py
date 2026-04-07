from abc import ABC

class UnivEmployee(ABC):

    def __init__(self, id, last_name, first_name, birth_date):
        self._id = id
        self._last_name = last_name
        self._first_name = first_name
        self._birth_date = birth_date
        self._salary = 0.0

    def set_id(self, id):
        self._id = id

    def set_last_name(self, name):
        self._last_name = name

    def set_first_name(self, name):
        self._first_name = name

    def set_birth_date(self, date):
        self._birth_date = date

    def get_id(self):
        return self._id

    def get_full_name(self):
        return f"{self._first_name} {self._last_name}"

    def get_salary(self):
        return self._salary

    def get_info(self):
        return f"{self._id} - {self.get_full_name()}"


class UnivProfessor(UnivEmployee):

    def __init__(self, id, last_name, first_name, birth_date, field, rank):
        super().__init__(id, last_name, first_name, birth_date)
        self._rank = rank
        self._field = field
        self._courses = []
        self._admin_position = ""

    def set_rank(self, rank):
        self._rank = rank

    def set_courses(self, courses_list):
        self._courses = courses_list

    def set_admin_position(self, position):
        self._admin_position = position

    def set_salary(self, amount):
        if self._rank == "Professor":
            self._salary = amount + 2000
        elif self._rank == "Doctor":
            self._salary = amount + 1000
        else:
            self._salary = amount


class UnivAdministrator(UnivEmployee):

    def __init__(self, id, last_name, first_name, birth_date, job_title):
        super().__init__(id, last_name, first_name, birth_date)
        self._job_title = job_title

    def set_job_title(self, title):
        self._job_title = title
