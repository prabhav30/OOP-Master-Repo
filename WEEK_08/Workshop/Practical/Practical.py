#Task 1.1 
import abc 

class Shape2D(abc.ABC):

    def __init__(self, width, height): 
        self.__width = width 
        self.__height = height

    @property
    def width(self): 
        return self.__width

    @witdth.setter
    def width(self,width): 
        self.__width = width
    
    @property
    def height(self): 
        return self.__height
    
    @height.setter
    def height(self, height): 
        self.__height = height
    

    #task 1.2
    @abc.abstractmethod
    def area(self) -> None: 
        raise NotImplementedError()


#task 2.1
    class Rectangle(Shape2D):

        def area(self) -> float: 
            return self.width * self.height

#test code 
# rectangle = Rectangle(10, 5)

# print(rectangle.width)
# print(rectangle.height)
# print(rectangle.area())    

#task 2.2
    if __name__ == "__main__":

        shapes = [
            Rectangle(3, 4),
            Rectangle(5, 6),
            Rectangle(2, 3)
        ]

        for shape in shapes:
            print(shape)

#task 2.3
class Sqaure(Rectangle): 

    def__init__(self, width): 
        super().__init__(width, width)

    def area(self): 
        return self.width * self.width

#task 2.4

    if __name__ == "__main__":
        shapes = [ 
            Sqauare(4),
            Rectangle(2,3), 
            Rectangle(6,3)
            Square(5)
        ]

        for shape in shapes: 
            print(shape)

#task 3.1

class Oval(Shape2D): 
    def __init__(self, width, height):
        super().__init__(width, height)
    
    def area(self):
        return 3.14 * (self.width / 2) * (self.height / 2)

#task 3.2 

if __name__ == "__main__":
    shapes = [
        Oval(3,4),
        Oval(2,5),
        Oval(4,6)
    ]

    for shape in shapes:
        print(shape)
        pass
    pass

#task 3.3 
class Circle(Oval):
    def __init__(self, radius): 
        super().__init__(width,width)

    def area(self): 
        return super().area()

#task 3.4
    if __name__ == "__main__":

    shapes = [
        Rectangle(3, 4),
        Rectangle(5, 6),
        Rectangle(2, 3)
    ]

    for shape in shapes:
        print("Width:", shape.width)
        print("Height:", shape.height)
        print("Area:", shape.area())
        print()
    

#task 4.1

class Shape3D(Shape2D):

    def __init__(self, width, height, depth):
        super().__init__(width, height)

        self.__depth = depth

    @property
    def depth(self):
        return self.__depth

    @depth.setter
    def depth(self, new_depth):
        self.__depth = new_depth

#task 4.2
@abc.abstractmethod
def volume(self):
    raise NotImplementedError()


def __str__(self):
    return (
        f"{self.__class__.__name__}\n"
        f"{self.width}x{self.height}x{self.depth}\n"
        f"Area: {self.area()}\n"
        f"Volume: {self.volume()}"
    )

#task 5.1 
class Box(Shape3D):

    def __init__(self, width, height, depth):
        super().__init__(width, height, depth)

    def volume(self):
        return self.width * self.height * self.depth

    def area(self):
        area_1 = self.width * self.height
        area_2 = self.width * self.depth
        area_3 = self.height * self.depth

        half_surface_area = area_1 + area_2 + area_3
        total_area = half_surface_area * 2
        return total_area

#task 5.2
     if __name__ == "__main__":
    shapes = [box(3, 4, 2),
              box(4, 2, 5)]

    for shape in shapes:
        print(shape)
        pass
    pass

#task 5.3    
class Cube(Box):

    def __init__(self, width):
        super().__init__(width, width, width)

    def area(self):
        return super().area()

    def volume(self):
        return super().volume()

#task 5.4
# Task 5.4
if __name__ == "__main__":
    shapes = [cube(4),
              box(2, 3, 4),
              box(2, 5, 3),
              cube(5)]

    for shape in shapes:
        print(shape)
        pass
    pass        

#task 6.1 
class ball(Shape3D):
    def __init__(self, width):
        super().___init__(width, width, width)
        self.__radius = width / 2
        return None

    @property
    def radius(self):
        return self.__radius


# Task 6.2
    def area(self):
        return 4 * pi * self.radius * self.radius

    def volume(self):
        return 4 * pi * self.radius * self.radius * self.radius / 3


# Task 6.3
if __name__ == "__main__":
    shapes = [ball(4),
              ball(3),
              ball(5)]

    for shape in shapes:
        print(shape)
        pass
    pass