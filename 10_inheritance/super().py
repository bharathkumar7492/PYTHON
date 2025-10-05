# super() = Function used in a child class to call methods from a parent class(superclass).
#           Allows you to extend the functionality of the inheritance methods.

'''         >>  without super()  <<                  '''

# class Circle:
#     def __init__(self, color, is_filled, radius):
#         self.color = color
#         self.is_filled = is_filled
#         self.radius = radius
#
# class Square:
#     def __init__(self, color, is_filled, width):
#         self.color = color
#         self.is_filled = is_filled
#         self.width = width
#
# class Triangle:
#     def __init__(self, color, is_filled, width, height):
#         self.color = color
#         self.is_filled = is_filled
#         self.width = width
#         self.height = height

'''         >>    with super()    <<                        '''

# class Shape:
#     def __init__(self, color, is_filled):
#         self.color = color
#         self.is_filled = is_filled
#
#     def describe(self):
#         print(f"it is {self.color} and {'filled' if self.is_filled else 'not filled'}")
#
# class Circle(Shape):
#     def __init__(self, color, is_filled, radius):
#         super().__init__(color, is_filled)
#         self.radius = radius
#
#     def describe(self):
#         print(f"its is a circle width an area of {3.14*self.radius * self.radius}cm")
#
# class Square(Shape):
#     def __init__(self, color, is_filled, width):
#         super().__init__(color, is_filled)
#         self.width = width
#
# class Triangle(Shape):
#     def __init__(self, color, is_filled, width, height):
#         super().__init__(color, is_filled)
#         self.width = width
#         self.height = height
#
# circle = Circle(color="red", is_filled=True, radius=5)
# square = Square(color="green ", is_filled=True, width=10)
# triangle = Triangle(color="yellow", is_filled=False, width=7, height=9)

# print(circle.color)
# print(circle.is_filled)
# print(f"{circle.radius}cm")
#
# print("---------------")
#
# print(square.color)
# print(square.is_filled)
# print(f"{square.width}cm")
#
# print("---------------")
#
# print(triangle.color)
# print(triangle.is_filled)
# print(f"{triangle.width}cm")
# print(f"{triangle.height}cm")

# circle.describe()
# square.describe()
# triangle.describe()

# ----------------------------------------------------------------------------------------------------

class Whatsapp:
    def __init__(self, chat, call):
        self.chat = chat
        self.call = call

class WhatsappV2(Whatsapp):
    def __init__(self, chat, call, status):
        super().__init__(chat, call)
        self.status = status

class WhatsappV3(Whatsapp):
    def __init__(self, chat, call, status, vc):
        super().__init__(chat,call)
        self.status = status
        self.vc = vc

v1 = Whatsapp(chat="message is sending", call="call is working")
v2 = WhatsappV2(chat="message is sending", call="call is working", status="status is showing")
v3 = WhatsappV3(chat="message is sending", call="call is working", status="status is showing", vc="vc is working")

# print(v1.chat)
# print(v1.call)

# print(v2.chat)
# print(v2.call)
# print(v2.status)

# print(v3.chat)
# print(v3.call)
# print(v3.status)
# print(v3.vc)

