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
