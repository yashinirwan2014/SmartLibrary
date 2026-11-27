import unittest
from unittest.mock import patch

import database


class SmartLibraryValidationTests(unittest.TestCase):
    def test_blank_book_title_is_rejected_before_database_connection(self):
        with patch.object(database, "connect") as connect:
            with self.assertRaises(ValueError):
                database.add_book(1, "   ", "An Author", 2)
            connect.assert_not_called()

    def test_negative_copy_count_is_rejected_before_database_connection(self):
        with patch.object(database, "connect") as connect:
            with self.assertRaises(ValueError):
                database.add_book(1, "A Book", "An Author", -1)
            connect.assert_not_called()

    def test_blank_member_name_is_rejected_before_database_connection(self):
        with patch.object(database, "connect") as connect:
            with self.assertRaises(ValueError):
                database.add_member(1, "   ")
            connect.assert_not_called()


if __name__ == "__main__":
    unittest.main()
