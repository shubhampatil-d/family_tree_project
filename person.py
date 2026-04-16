class Person:
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender  # "Male" or "Female"
        
        self.mother = None
        self.father = None
        self.spouse = None
        
        self.children = []