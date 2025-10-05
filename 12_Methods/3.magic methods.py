# Magic methods = Dunder methods(double underscore) __init__, __str__, __eq__
#                 They are automatically called by many of Python's built-in operations.
#                 They allow developers to define or customize the behavior of objects


class Book:

    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f"'{self.title}' by {self.author}"

    def __eq__(self, other):
        return self.title == other.title  and self.author == other.author

    def __lt__(self, other):
        return self.num_pages < other.num_pages

    def __gt__(self, other):
        return self.num_pages > other.num_pages

    def __add__(self, other):
        return f"{self.num_pages + other.num_pages} pages"

    def __contains__(self, item):
        return item in self.title or item in self.author

    def __getitem__(self, item):
        if item == "title":
            return self.title
        elif item == "author":
            return self.author
        elif item == "num_pages":
            return self.num_pages
        else:
            return f"key '{item}' was not found"


book1 = Book("The Hobbit","J.R.R. Tolkien", 310)
book2 = Book("Harry Potter and The Philosopher's Stone", "J.K. Rowling", 223)
book3 = Book("The Loin, the Witch and the Wardrobe", "C.S. Lewis", 172)
book4 = Book("The Hobbit","J.R.R. Tolkien", 310)

# '''__str__'''
# print(book1)
# print(book2)
# print(book3)

# '''__eq__'''
# print(book1 == book2)
# print(book1 == book4)
#
# '''__lt__'''
# print(book1 < book2)    #False

# '''__gt__'''
# print(book2 > book3)

# '''__add__'''
# print(book3 + book4)

# '''__contain__'''
# print("Loin" in book3)
# print("J.R.R. Tolkien" in book1)
# print("The Harry Potter" in book2)

print(book1['title'])
print(book2['title'])
print(book2['author'])
print(book3['num_pages'])
print(book3['video'])


