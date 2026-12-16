from icontract import require, ensure, snapshot, invariant

# TODO: Add the contracts described in the handout.

class Student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    def update_mark(self, mark):
        self.mark = mark

    def has_passed(self):
        return self.mark >= 50

s1 = Student("Alice", 65)
print(s1.has_passed())
s1.update_mark(45)
print(s1.has_passed())
# s1.update_mark(110)
# Student("", 50)
# Student("Alice", -1)
