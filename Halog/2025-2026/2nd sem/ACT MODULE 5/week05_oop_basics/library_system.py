class Book_rbh:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def display_book_rbh(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Year:", self.year)
        print()

book1_rbh = Book_rbh("Python Programming", "John Smith", 2022)
book2_rbh = Book_rbh("Data Science Basics", "Jane Doe", 2021)
book3_rbh = Book_rbh("Web Development", "Mike Johnson", 2023)

book1_rbh.display_book_rbh()
book2_rbh.display_book_rbh()
book3_rbh.display_book_rbh()
