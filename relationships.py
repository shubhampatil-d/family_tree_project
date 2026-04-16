def get_siblings(person):
    if not person or not person.mother:
        return []

    siblings = []

    for child in person.mother.children:
        if child.name != person.name:
            siblings.append(child.name)

    return siblings


def get_maternal_aunt(person):
    if not person or not person.mother:
        return []

    mother = person.mother
    aunts = []

    if not mother.mother:
        return []

    # mother's siblings
    for child in mother.mother.children:
        if child.name != mother.name and child.gender == "Female":
            aunts.append(child.name)

    return aunts


def get_paternal_uncle(person):
    if not person or not person.father:
        return []

    father = person.father
    uncles = []

    if not father.mother:
        return []

    # father's siblings
    for child in father.mother.children:
        if child.name != father.name and child.gender == "Male":
            uncles.append(child.name)

    return uncles

def get_brother_in_law(person):
    if not person:
        return []

    result = []

    # 1. Spouse's brothers
    if person.spouse and person.spouse.mother:
        for child in person.spouse.mother.children:
            if child.gender == "Male" and child.name != person.spouse.name:
                result.append(child.name)

    # 2. Sibling's husbands
    if person.mother:
        for sibling in person.mother.children:
            if sibling.name != person.name and sibling.spouse:
                if sibling.spouse.gender == "Male":
                    result.append(sibling.spouse.name)

    return result


def get_sister_in_law(person):
    if not person:
        return []

    result = []

    # 1. Spouse's sisters
    if person.spouse and person.spouse.mother:
        for child in person.spouse.mother.children:
            if child.gender == "Female" and child.name != person.spouse.name:
                result.append(child.name)

    # 2. Sibling's wives
    if person.mother:
        for sibling in person.mother.children:
            if sibling.name != person.name and sibling.spouse:
                if sibling.spouse.gender == "Female":
                    result.append(sibling.spouse.name)

    return result