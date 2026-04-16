from person import Person
from relationships import (
    get_siblings,
    get_maternal_aunt,
    get_paternal_uncle,
    get_brother_in_law,
    get_sister_in_law
)

class FamilyTree:
    def __init__(self):
        self.members = {}  # name → Person object

    def add_person(self, name, gender):
        person = Person(name, gender)
        self.members[name] = person
        return person
    
    def get_person(self, name):
        return self.members.get(name)
    

    def add_child(self, mother_name, child_name, gender):
        mother = self.get_person(mother_name)

        # ❌ mother not found
        if not mother:
            return "PERSON_NOT_FOUND"

        # ❌ not a female
        if mother.gender != "Female":
            return "CHILD_ADDITION_FAILED"

        # ✅ create child
        child = Person(child_name, gender)

        # link relations
        child.mother = mother
        child.father = mother.spouse

        mother.children.append(child)

        # also add child to father
        if mother.spouse:
            mother.spouse.children.append(child)

        # add to family
        self.members[child_name] = child

        return "CHILD_ADDITION_SUCCEEDED"
    
    


    def get_relationship(self, name, relationship):
        person = self.get_person(name)

        if not person:
            return "PERSON_NOT_FOUND"

        if relationship == "Siblings":
            result = get_siblings(person)

        elif relationship == "Maternal-Aunt":
            result = get_maternal_aunt(person)

        elif relationship == "Paternal-Uncle":
            result = get_paternal_uncle(person)

        elif relationship == "Brother-in-law":
            result = get_brother_in_law(person)

        elif relationship == "Sister-in-law":
            result = get_sister_in_law(person)

        else:
            return "NONE"

        return " ".join(result) if result else "NONE"