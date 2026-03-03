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

class Book:
    """Blueprint for a book entity defining attributes and methods[cite:21]."""
    
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.checked_out = False

    def check_in_or_out(self):
        """Toggles status between checked in and checked out[cite: 41]."""
        self.checked_out = not self.checked_out
        status = "Checked out" if self.checked_out else "Checked in"
        print(f"The book {self.title} by {self.author} is now {status}.")

    def display_info(self):
        """Displays the book information[cite: 31]."""
        status = "Checked out" if self.checked_out else "Available"
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Status: {'Checked out' if self.checked_out else 'Available'}")        


