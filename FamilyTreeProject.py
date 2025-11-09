import json

class Person:
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender
        self.parents = []
        self.children = []

class FamilyTree:
    def __init__(self):
        self.members = {}

    # ---------------------- Add Member ----------------------
    def add_member(self, name, gender):
        if name not in self.members:
            self.members[name] = Person(name, gender)
            print(f"{name} has been added to the family.")
        else:
            print(f"{name} is already in the family.")

    # ---------------------- Add Relationship ----------------------
    def add_parent_child(self, parent_name, child_name):
        if parent_name in self.members and child_name in self.members:
            parent = self.members[parent_name]
            child = self.members[child_name]
            if child not in parent.children:
                parent.children.append(child)
            if parent not in child.parents:
                child.parents.append(parent)
            print(f"{parent_name} is now a parent of {child_name}.")
        else:
            print("One or both names not found in the family.")

    # ---------------------- Get Relationships ----------------------
    def get_children(self, name):
        if name in self.members:
            children = [child.name for child in self.members[name].children]
            return children if children else ["No children found."]
        return ["Name not found in family."]

    def get_parents(self, name):
        if name in self.members:
            parents = [parent.name for parent in self.members[name].parents]
            return parents if parents else ["No parents found."]
        return ["Name not found in family."]

    def get_siblings(self, name):
        if name in self.members:
            person = self.members[name]
            siblings = set()
            for parent in person.parents:
                for child in parent.children:
                    if child.name != name:
                        siblings.add(child.name)
            return list(siblings) if siblings else ["No siblings found."]
        return ["Name not found in family."]

    # ---------------------- Show All Members ----------------------
    def show_all_members(self):
        if not self.members:
            print("No members in the family yet.")
            return
        print("\nFamily Members:")
        for name, person in self.members.items():
            print(f"- {name} ({person.gender})")

    # ---------------------- Search Member ----------------------
    def search_member(self, keyword):
        results = [name for name in self.members if keyword.lower() in name.lower()]
        return results if results else ["No member found."]

    # ---------------------- Display Family Tree ----------------------
    def display_family_tree(self, root_name, level=0):
        if root_name not in self.members:
            print("Member not found.")
            return
        print("   " * level + f"↳ {root_name}")
        for child in self.members[root_name].children:
            self.display_family_tree(child.name, level + 1)

    # ---------------------- Gender Summary ----------------------
    def gender_summary(self):
        males = sum(1 for p in self.members.values() if p.gender.lower() == "male")
        females = sum(1 for p in self.members.values() if p.gender.lower() == "female")
        print(f"\nFamily Summary:")
        print(f"Total Members: {len(self.members)}")
        print(f"Males: {males}")
        print(f"Females: {females}")

    # ---------------------- Save / Load Data ----------------------
    def save_to_file(self, filename="family_data.json"):
        data = {
            name: {
                "gender": person.gender,
                "parents": [p.name for p in person.parents],
                "children": [c.name for c in person.children]
            }
            for name, person in self.members.items()
        }
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print("Family data saved successfully!")

    def load_from_file(self, filename="family_data.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
            for name, info in data.items():
                self.add_member(name, info["gender"])
            for name, info in data.items():
                for child_name in info["children"]:
                    if name in self.members and child_name in self.members:
                        self.add_parent_child(name, child_name)
            print("Family data loaded successfully!")
        except FileNotFoundError:
            print("No saved data found.")

# ================================================================
def main():
    tree = FamilyTree()

    while True:
        print("\n*********** Family Tree Generator ***********")
        print("1.  Add new member")
        print("2.  Define parent-child relationship")
        print("3.  View a member's children")
        print("4.  View a member's parents")
        print("5.  View a member's siblings")
        print("6.  View all family members")
        print("7.  Search a member")
        print("8.  Display family tree (text-based)")
        print("9.  View gender summary")
        print("10. Save data to file")
        print("11. Load data from file")
        print("12. Exit")
        print("****************************************************")

        choice = input("Enter your choice (0-11): ")

        if choice == "1":
            name = input("Enter member name: ")
            gender = input("Enter gender (male/female): ")
            tree.add_member(name, gender)

        elif choice == "2":
            parent = input("Enter parent name: ")
            child = input("Enter child name: ")
            tree.add_parent_child(parent, child)

        elif choice == "3":
            name = input("Enter member name: ")
            print("Children:", tree.get_children(name))

        elif choice == "4":
            name = input("Enter member name: ")
            print("Parents:", tree.get_parents(name))

        elif choice == "5":
            name = input("Enter member name: ")
            print("Siblings:", tree.get_siblings(name))

        elif choice == "6":
            tree.show_all_members()

        elif choice == "7":
            keyword = input("Enter name or part of name to search: ")
            print("Results:", tree.search_member(keyword))

        elif choice == "8":
            root = input("Enter root member name: ")
            tree.display_family_tree(root)

        elif choice == "9":
            tree.gender_summary()

        elif choice == "10":
            tree.save_to_file()

        elif choice == "11":
            tree.load_from_file()

        elif choice == "0":
            print("Thank you! Exiting the program.")
            break

        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
