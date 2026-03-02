from pathlib import Path # Resolves the NameError for 'Path'


# --- Helper Functions ---
def read_or_creat_file(file_path):
    """Checks if a file exists; if not, creates it with sample text."""
    if not file_path.exists():
        file_path.write_text("Title: The Great Gatsby\nAuthor: F. Scott Fitzgerald")
        print(f"File created: {file_path}")
    else:
        print(f"Reading from: {file_path}")


# --- Book Class ---
class Book:
    """Represents a book with title, author, ISBN, and availability."""

    def __init__(self, title: str, author: str, isbn: str):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.checked_out = False

    def check_out(self):
        """Marks the book as checked out if available."""
        if self.checked_out:
            print(f"Cannot check out '{self.title}'; already checked out.")
            return False
        self.checked_out = True
        print(f"'{self.title}' has been checked out.")
        return True

    def check_in(self):
        """Marks the book as available if it was checked out."""
        if not self.checked_out:
            print(f"'{self.title}' is already checked in.")
            return False
        self.checked_out = False
        print(f"'{self.title}' has been checked in.")
        return True

    def display_info(self):
        """Prints the book's details to stdout."""
        status = "Checked out" if self.checked_out else "Available"
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Status: {status}")


# --- Simple test/demo ---
if __name__ == "__main__":
    # create two book objects
    book1 = Book("1984", "George Orwell", "0451524934")
    book2 = Book("To Kill a Mockingbird", "Harper Lee", "0061120081")

    # display initial info
    print("--- Initial state ---")
    book1.display_info()
    book2.display_info()

    # check out and in book1
    print("\n--- Testing check out/in on book1 ---")
    book1.check_out()
    book1.check_out()     # try checking out again
    book1.display_info()
    book1.check_in()
    book1.check_in()      # try checking in again

    # operate on book2
    print("\n--- Testing book2 operations ---")
    book2.check_out()
    book2.display_info()
    book2.check_in()
    book2.display_info()

