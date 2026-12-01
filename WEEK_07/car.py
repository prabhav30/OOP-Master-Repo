#
# Academic Integrity Statement
# filename: "car.py"
# author: Prabhav Mayankkumar BHAGAT
# student id: 524555
# email: 524555@learning.eynesbury.edu.au
# date: 01/12/2026
#
# This is all my own work as per the Eynesbury College Academic Integrity Policy 

# class Car: 
#     def __init__(self, topSpeed): 
#         self.speed = 0
#         self.setTopSpeed(topSpeed)
    
#     def setTopSpeed(self,topSpeed):
#         if topSpeed > 0: 
#             self.topSpeed = topSpeed 
#         else: 
#             raise Exception("Invalid top speed: "+str(topSpeed))
    
#     def getTopSpeed(self): 
#         return self.topSpeed
    
#     def getSpeed(self):
#         return self.speed 

#     def accelerate(self): 
#         self.speed += 10
#         if self.speed > self.topSpeed: 
#             self.speed = self.topSpeed 
#             raise Exception("Cannot accelerate above top speed: "+str(self.topSpeed))
    
#     def decelerate(self): 
#         self.speed -= 10

#         if self.speed < 0: 
#             self.speed = 0 
#             raise Exception("Cannot decelerate below zero !")
    
#     def __str__(self): 
#         return "Car going " + str(self.speed) + "/" + str(self.topSpeed) + " kmph."

# #TASK2.1
# car1 = Car(250)
# print(car1)

# #TASK2.2 & TASK2.3
# try:
#     car2 = Car(-99)
#     print(car2)
# except Exception as e:
#     print(e)

# #TASK2.4 & TASK2.5
# try:
#     for i in range(30):
#         car1.accelerate()
#         print(car1)

# except Exception as e:
#     print(e)

# #TASK2.6 & TASK2.7
#     for i in range(30):
#             try:
#                 car1.decelerate()
#                 print(car1)

#             except Exception as e:
#                 print(e)

# #TASK8 
# try:
#     topSpeed = float(input("Enter the top speed: "))
#     car1.setTopSpeed(topSpeed)

# except ValueError as e:
#     print(e)


#TASK 3.1 
class SpeedException(Exception): 
    pass 

class NoDriverException(Exception):
    def __init__(self):
        super().__init__("Cannot drive without a Driver")

class Car: 
    def __init__(self, topSpeed): 
        self.speed = 0
        self.__driver = None
        self.setTopSpeed(topSpeed)

    def setDriver(self, driver):
        self.__driver = driver
    
    def setTopSpeed(self,topSpeed):
        if topSpeed > 0: 
            self.topSpeed = topSpeed 
        else: 
            raise SpeedException("Invalid top speed: "+str(topSpeed))
    
    def getTopSpeed(self): 
        return self.topSpeed
    
    def getSpeed(self):
        return self.speed 

    def accelerate(self):
        if self.__driver == None:
            raise NoDriverException()

        self.speed += 10

        if self.speed > self.topSpeed:
            self.speed = self.topSpeed
            raise SpeedException("Cannot accelerate above top speed: " + str(self.topSpeed))
    
    def decelerate(self):
        if self.__driver == None:
            raise NoDriverException()

        self.speed -= 10

        if self.speed < 0:
            self.speed = 0
            raise SpeedException("Cannot decelerate below 0!")
    
        def __str__(self): 
            return "Car going " + str(self.speed) + "/" + str(self.topSpeed) + " kmph."



# car1 = Car(100)
# print(car1)
# car1.accelerate()
# car1.accelerate()
# car1.accelerate()
# print(car1)
# car1.decelerate()
# print(car1)


