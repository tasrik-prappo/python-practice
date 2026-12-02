class LibraryFacility:
    def __init__(self, code: str, capacity: object) -> None:
        self.code: str = code
        if not isinstance(capacity, int):
            raise ValueError("Capacity must be an integer")


class Book:
    def __init__(self, title: str, author: str) -> None:
        self.title: str = title
        self.author: str = author


class Library:
    def __init__(self, name: str, code: str, capacity: int) -> None:
        self.name: str = name
        self.books: list[str] = []
        self.facility: LibraryFacility = LibraryFacility(code,capacity)

    def capacity(self) -> int:


    def list_books(self) -> str:
        return [f"{}"]