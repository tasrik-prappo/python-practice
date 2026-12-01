class Book:
    def __init__(self, title: str, author: str) -> None:
        self.title: str = title
        self.author: str = author


class Library:
    def __init__(self, name: str) -> None:
        self.name: str = name
        self.books: list[Book] = []

    def add_book(self, book: Book) -> None:
        self.books.append(book)

    def list_book(self) -> list[str]:
        return [f"{book.title} by {book.author}" for book in self.books]


def main() -> None:
    library: Library = Library("NSU Central Library")

    book1: Book = Book("Introduction to Calculus", "Howard Anton")
    book2: Book = Book("Harry Potter and the Philosopher Stone", "J.K. Rowling")
    book3: Book = Book("Introduction to Java", "Yiang")

    print(library.name)

    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)

    for book in library.list_book():
        print(book)


if __name__ == "__main__":
    main()