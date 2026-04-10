class Person_rbh:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display_info_rbh(self):
        print("Name:", self.name)
        print("Age:", self.age)

p1_rbh = Person_rbh("Juan", 20)
p1_rbh.display_info_rbh()
