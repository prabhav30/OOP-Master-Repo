from icontract import require, ensure


class Student:
    @require(lambda name: isinstance(name, str) and len(name) > 0)
    @require(lambda mark: isinstance(mark, int) and 0 <= mark <= 100)
    @ensure(lambda self, mark: self.mark == mark)
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    @require(lambda mark: isinstance(mark, int) and 0 <= mark <= 100)
    @ensure(lambda self, mark: self.mark == mark)
    def update_mark(self, mark):
        self.mark = mark

    @ensure(lambda result: isinstance(result, bool))
    @ensure(lambda self, result: result == (self.mark >= 50))
    def has_passed(self):
        return self.mark >= 50


s1 = Student("Alice", 65)
print(s1.has_passed())  # True

s1.update_mark(45)
print(s1.has_passed())  # False
