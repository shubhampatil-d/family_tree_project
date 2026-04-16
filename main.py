import sys
from family_tree import FamilyTree

def main():
    tree = FamilyTree()

    # ---- INITIAL FAMILY SETUP ----
    tree.add_person("Margaret", "Female")
    tree.add_person("Arthur", "Male")

    tree.members["Margaret"].spouse = tree.members["Arthur"]
    tree.members["Arthur"].spouse = tree.members["Margaret"]

    # ---- ADD GRANDPARENTS ----
    tree.add_person("Queen", "Female")
    tree.add_person("King", "Male")

    tree.members["Queen"].spouse = tree.members["King"]
    tree.members["King"].spouse = tree.members["Queen"]

    # connect Margaret to Queen
    tree.members["Margaret"].mother = tree.members["Queen"]
    tree.members["Margaret"].father = tree.members["King"]

    tree.members["Queen"].children.append(tree.members["Margaret"])

    # ---- ADD AUNT ----
    tree.add_child("Queen", "Alice", "Female")

    
    # (You can add more initial members if needed)

    # ---- READ FILE ----
    file_path = "input.txt"

    with open(file_path, "r") as file:
        for line in file:
            if not line.strip():
                continue
            command = line.strip().split()

            if command[0] == "ADD_CHILD":
                mother, child, gender = command[1], command[2], command[3]
                print(tree.add_child(mother, child, gender))

            elif command[0] == "GET_RELATIONSHIP":
                name, relation = command[1], command[2]
                print(tree.get_relationship(name, relation))

if __name__ == "__main__":
    main()







# from person import Person
# from family_tree import FamilyTree

# p1 = Person("Arthur", "Male")
# p2 = Person("Margaret", "Female")

# p1.spouse = p2
# p2.spouse = p1

# print(p1.name, p1.spouse.name)





# tree = FamilyTree()

# # create parents
# tree.add_person("Margaret", "Female")
# tree.add_person("Arthur", "Male")

# # set spouse
# tree.members["Margaret"].spouse = tree.members["Arthur"]
# tree.members["Arthur"].spouse = tree.members["Margaret"]

# # add child
# print(tree.add_child("Margaret", "Bill", "Male"))

# # check
# child = tree.get_person("Bill")
# print(child.mother.name)  # Margaret
# print(child.father.name)  # Arthur



# # add more children
# tree.add_child("Margaret", "Charlie", "Male")
# tree.add_child("Margaret", "Percy", "Male")

# # test siblings
# print(tree.get_relationship("Bill", "Siblings"))


# # create grandparents
# tree.add_person("Queen", "Female")
# tree.add_person("King", "Male")

# tree.members["Queen"].spouse = tree.members["King"]
# tree.members["King"].spouse = tree.members["Queen"]

# # connect Margaret to Queen (as daughter)
# tree.members["Margaret"].mother = tree.members["Queen"]
# tree.members["Margaret"].father = tree.members["King"]

# tree.members["Queen"].children.append(tree.members["Margaret"])

# # add aunt
# tree.add_child("Queen", "Alice", "Female")  # Margaret's sister

# # test maternal aunt
# print(tree.get_relationship("Bill", "Maternal-Aunt"))




# # Add spouse for sibling
# tree.add_person("Bob", "Male")
# tree.members["Alice"].spouse = tree.members["Bob"]
# tree.members["Bob"].spouse = tree.members["Alice"]

# # Test brother-in-law
# print(tree.get_relationship("Bill", "Brother-in-law"))

# # Test sister-in-law
# print(tree.get_relationship("Bill", "Sister-in-law"))