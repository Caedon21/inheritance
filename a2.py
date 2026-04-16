# Phthon code to demonstrate how parent constroctors
# are called

#parent class
class person( object ):

    # __init__ is known as the constroctor
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)

#child class
class Employee(person):
    def __init__(self, name, idnumber, salary, post):
        self.salary = salary
        self.post = post

        # invoking the __init__ of the parent class
        person.__init__(self, name, idnumber)

# creation of an object var or an instance
a = Employee('Rahul', 886012, 200000, "Intern")

# calling a function of the class using its instance
a.display()