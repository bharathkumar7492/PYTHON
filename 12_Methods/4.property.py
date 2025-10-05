# @property = Decorator used to define a methods as a property (it can be accessed like an attribute)
#             Benefits: Add additional logic when read, write, or delete attributes
#             Gives you getter, setter, and deleter method


class Rectangle:

    def __init__(self,width, height):
        self._width = width
        self._height = height
    ''' that underscore make it private means internal'''

    @property
    def width(self):
        return f"{self._width:.1f}cm"

    @property
    def height(self):
        return f"{self._height:.1f}cm"

    @width.setter
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be greater than zero")

    @height.setter
    def height(self, new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print("Height must be greater than zero")

    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")

    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")


rectangle = Rectangle(5,10)

# print(rectangle.width)
# print(rectangle.height)

'''raw'''
# print(rectangle._width)
# print(rectangle._height)

'''for error check'''
# rectangle.width = 0
# rectangle.height = -5

rectangle.width = 3
rectangle.height = 6

del rectangle.width
del rectangle.height

