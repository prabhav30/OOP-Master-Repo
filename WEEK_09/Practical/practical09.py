# Academic Integrity Statement
# filename: "practical09.py"
# author: Prabhav BHAGAT
# student id: 524555
# email: 524555@learning.eynesbury.edu.au
# date: 16/12/26
#
# This is all my own work as per the Eynesbury College Academic Integrity Policy 


class Date:
    monthNames = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    @classmethod
    def getMonthName(cls, number):
        return cls.monthNames[number - 1]

    @classmethod
    def getDaysInMonth(cls, month, year=1):
        if month == 2:
            if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
                return 29
            return 28

        if month in (4, 6, 9, 11):
            return 30

        return 31
            
    @classmethod
    def isValidYear(cls, year):
        return type(year) is int

    @classmethod
    def isValidMonth(cls, month):
        return type(month) is int and 1 <= month <= 12

    @classmethod
    def isValidDay(cls, day, month, year):
        return (
            type(day) is int
            and cls.isValidMonth(month)
            and cls.isValidYear(year)
            and 1 <= day <= cls.getDaysInMonth(month, year)
        )


    def __init__(self, day, month, year):
            if not Date.isValidYear(year):
                raise Exception("Invalid year")
            if not Date.isValidMonth(month):
                raise Exception("Invalid month")
            if not Date.isValidDay(day, month, year):
                raise Exception("Invalid day")

            self.day = day
            self.month = month
            self.year = year

    def __str__(self):
            return f"{self.day} {Date.getMonthName(self.month)}, {self.year}"

    def __lt__(self, other):
            return (self.year, self.month, self.day) < (other.year, other.month, other.day)