from Book import Book


class Ebook(Book):
    """Child class that inherits from Book and extends functionality."""
    def __init__(self, title, author, isbn, download_link, file_size):
        # Inherit attributes from the parent class [cite: 32]
        super().__init__(title, author, isbn)
        self.download_link = download_link
        self.file_size = file_size

    def display_info(self):
        """Overrides parent method to include ebook-specific info[cite: 42]."""
        super().display_info()
        print(f"Download Link: {self.download_link}")
        print(f"File Size: {self.file_size} MB")