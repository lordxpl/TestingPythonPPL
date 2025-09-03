import unittest
from book import Book
from book_manager import BookManager

class TestBookManager(unittest.TestCase):
    def setUp(self):
        self.book_manager = BookManager()

    def test_add_book(self):
        """Test menambahkan buku"""
        book = Book("Pemrograman", "Andi", 2020)
        self.book_manager.add_book(book)
        self.assertEqual(1, self.book_manager.get_book_count())

    def test_remove_existing_book(self):
        """Test menghapus buku yang ada"""
        book = Book("Basis Data", "Erlangga", 2021)
        self.book_manager.add_book(book)
        removed = self.book_manager.remove_book("Basis Data")
        self.assertTrue(removed)
        self.assertEqual(0, self.book_manager.get_book_count())

    def test_remove_non_existing_book(self):
        """Test menghapus buku yang tidak ada"""
        removed = self.book_manager.remove_book("Algoritma")
        self.assertFalse(removed)  # harus False karena buku tidak ada
        self.assertEqual(0, self.book_manager.get_book_count())

    def test_find_books_by_author(self):
        """Test mencari buku berdasarkan author"""
        book1 = Book("Python Dasar", "Andi", 2020)
        book2 = Book("Pemrograman Lanjut", "Andi", 2021)
        book3 = Book("Jaringan Komputer", "Budi", 2019)

        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)
        self.book_manager.add_book(book3)

        books_by_andi = self.book_manager.find_books_by_author("Andi")
        self.assertEqual(2, len(books_by_andi))
        self.assertIn(book1, books_by_andi)
        self.assertIn(book2, books_by_andi)

    def test_get_all_books(self):
        """Test mendapatkan semua buku"""
        book1 = Book("Sistem Operasi", "Citra", 2018)
        book2 = Book("Machine Learning", "Dodi", 2022)

        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)

        all_books = self.book_manager.get_all_books()
        self.assertEqual(2, len(all_books))
        self.assertIn(book1, all_books)
        self.assertIn(book2, all_books)

    def test_add_book_fail(self):
        """Sengaja gagal: jumlah buku salah"""
        book = Book("Pemrograman", "Andi", 2020)
        self.book_manager.add_book(book)
        # Harusnya 1, tapi kita sengaja tes 2
        self.assertEqual(2, self.book_manager.get_book_count())
    
    def test_remove_existing_book_fail(self):
        """Sengaja gagal: hasil hapus dibalik"""
        book = Book("Basis Data", "Erlangga", 2021)
        self.book_manager.add_book(book)
        removed = self.book_manager.remove_book("Basis Data")
        # Harusnya True, tapi kita paksa cek False
        self.assertFalse(removed)
    def test_find_books_by_author_fail(self):
        """Sengaja gagal: jumlah buku oleh author salah"""
        book1 = Book("Python Dasar", "Andi", 2020)
        book2 = Book("Pemrograman Lanjut", "Andi", 2021)

        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)

        books_by_andi = self.book_manager.find_books_by_author("Andi")
        # Harusnya 2, tapi kita tes 3
        self.assertEqual(3, len(books_by_andi))




if __name__ == '__main__':
    unittest.main()
