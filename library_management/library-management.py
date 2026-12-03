class Book:
    def __init__(self, title : str) -> None:
        self.title = title
        self.is_available = True
        self.borrowed_by = None

    def __str__(self) -> str:
        availability = "Available" if self.is_available else "Not available"
        return f"{self.title} — {availability}"



class Member:
    def __init__(self, name : str, member_id : str) -> None:
        self.name = name
        self.member_id = member_id

    def __str__(self) -> str:
        return f"{self.name} ({self.member_id})"

class Library:
    def __init__(self) -> None:
        self.members = []
        self.books = []
        self.borrowed_book_record = {}   

    def __len__(self):
        return len(self.books)

    def __iter__(self)->None:
        return iter(self.books)

    def __contains__(self, item) -> bool:
        return item in self.books   

    def add_book(self, *book : Book) -> None:
        for b in book:
            self.books.append(b)

    def register_member(self, member : Member) -> None:
        self.members.append(member)


    def borrow_book(self, title : Book, member_id : Member) -> str:
        if title not in self.books:
            raise ValueError("Don't have this book")
        for book in self.books:
            if book.title == title.title:
                self.borrowed_book_record[title.title] = member_id.member_id
                title.is_available = False
                title.borrowed_by = self.borrowed_book_record[title.title]
                return f"{title.title} given to {member_id}"
             


    def return_book(self, title: Book) -> str:
        if title not in self.borrowed_book_record:
            raise ValueError(f"'{title.title}' was not borrowed")
        
        title.is_available = True
        title.borrowed_by = None
        del self.borrowed_book_record[title]
        return f"{title.title} returned successfully"

    def available_books(self) -> list:
        available = []
        for book in self.books:
            if book.is_available:
                available.append(book.title)
        return available

apeksha = Book("apeksha")
secret = Book("The secret")
power = Book("The Power")
adarsh = Member("Adarsh", "#001")
laksha = Library()
laksha.add_book(apeksha,secret,power)
laksha.register_member(Member("Adarsh", "#001"))
print(laksha.borrow_book(apeksha,adarsh))
print(laksha.available_books())

print(laksha.borrowed_book_record)
for book in laksha:
    print(book)

print(apeksha in laksha)
print(len(laksha))