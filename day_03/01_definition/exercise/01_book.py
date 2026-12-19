class Book:
    def __init__(self, title, genre, author):
        self.title = title
        self.genre = genre
        self.author=author
    def __str__(self) -> str:
        return f"Title:{self.title} Genre: {self.genre} Author: {self.author}"




book1 = Book(title="Hobbilt",genre="Fantasry",author="Tokien")
book2 = Book(title="Dune",genre="Scie-Fi",author="Herbert")
print(book1)