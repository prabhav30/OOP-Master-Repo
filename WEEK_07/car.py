#
# Academic Integrity Statement
# filename: "car.py"
# author: Prabhav Mayankkumar BHAGAT
# student id: 524555
# email: 524555@learning.eynesbury.edu.au
# date: 01/12/2026
#
# This is all my own work as per the Eynesbury College Academic Integrity Policy 

class Car: 
    def __init__(self, topSpeed): 
        self.speed = 0
        self.setTopSpeed(topSpeed)
    
    def setTopSpeed(self,topSpeed):
        if topSpeed > 0: 
            self.topSpeed = topSpeed 
        else: 
            raise Exception("Invalid top speed: "+str(topSpeed))
    
    def getTopSpeed(self): 
        return self.topSpeed
    
    def getSpeed(self):
        return self.speed 

    def accelerate(self): 
        self.speed += 10
        if self.speed > self.topSpeed: 
            self.speed = self.topSpeed 
            raise Exception("Cannot accelerate above top speed: "+str(self.topSpeed))
    
    def decelerate(self): 
        self.speed -= 10

        if self.speed < 0: 
            self.speed = 0 
            raise Exception("Cannot decelerate below zero !")
    
    def __str__(self): 
        return "Car going " + str(self.speed) + "/" + str(self.topSpeed) + " kmph."


car1 = Car(100)
print(car1)
car1.accelerate()
car1.accelerate()
car1.accelerate()
print(car1)
car1.decelerate()
print(car1)
