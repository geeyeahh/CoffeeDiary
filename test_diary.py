import unittest
from pathlib import Path

# importing our different files for testing
from coffee import CoffeeEntry
from storage import CoffeeStorage
from validation import validate_entry

# using the moore textbook Chapter 10 Unittest demo

class TestCoffeeDiary(unittest.TestCase):

    def setUp(self):
        # Create a separate csv file for testing
        self.test_file = Path(__file__).with_name("test_data.csv")
        self.storage = CoffeeStorage(self.test_file)

        # starting each test with an empty csv file
        self.storage._save_entries([])

    def tearDown(self):
        # remove the test csv file after each test
        if self.test_file.exists():
            self.test_file.unlink()

    def test_add_entry(self):
        # create a new coffee entry
        coffee = CoffeeEntry(
            coffee_name="Pumpkin Spice Latte",
            entry_type="Cafe Drink",
            cafe_name="Starbucks",
            origin="Brazil",
            roast_level=3,
            price=6.56,
            rating=5,
            notes="Smooth and creamy."
        )

        # add the coffee entry to storage
        self.storage.add_entry(coffee)

        # retrive the saved entries
        entries = self.storage.load_entries()

        # check that the coffee was successfully added!
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0].coffee_name, "Pumpkin Spice Latte")
        self.assertEqual(entries[0].rating, 5)

    def test_get_entry(self):
        # create and save a coffee entry
        coffee = CoffeeEntry(
            coffee_name="French Vanilla",
            entry_type="Cafe Drink",
            cafe_name="Tim Hortons",
            origin="Brazil",
            roast_level=2,
            price=3.50,
            rating=4,
            notes="Very sweet."
        )

        self.storage.add_entry(coffee)

        # retrieve the saved coffee using its ID
        saved_coffee = self.storage.get_entry(coffee.id)

        # check that the correct coffee was retrieved
        self.assertIsNotNone(saved_coffee)
        self.assertEqual(saved_coffee.coffee_name, "French Vanilla")
        self.assertEqual(saved_coffee.price, 3.50)

    def test_update_entry(self):
        # create and save a coffee entry
        coffee = CoffeeEntry(
            coffee_name="Vanilla Latte",
            entry_type="Cafe Drink",
            cafe_name="Local Cafe",
            origin="Colombia",
            roast_level=2,
            price=5.50,
            rating=1,
            notes="Not sweet enough."
        )

        self.storage.add_entry(coffee)

        # update the coffee's information
        coffee.coffee_name = "Caramel Latte"
        coffee.price = 7.00
        coffee.rating = 2

        # save the updated entry
        self.storage.update_entry(coffee)
        updated_coffee = self.storage.get_entry(coffee.id)

        # checking that the info was updated correctly
        self.assertEqual(updated_coffee.coffee_name, "Caramel Latte")
        self.assertEqual(updated_coffee.price, 7.00)
        self.assertEqual(updated_coffee.rating, 2)

    def test_delete_entry(self):
        # create and save a coffee entry
        coffee = CoffeeEntry(
            coffee_name="Latte",
            entry_type="Cafe Drink",
            cafe_name="Local Cafe",
            origin="Colombia",
            roast_level=5,
            price=6.50,
            rating=5,
            notes="Perfectly smooth and creamy."
        )

        self.storage.add_entry(coffee)

        # delete the saved coffee entry
        self.storage.delete_entry(coffee.id)

        # trying to retrieve the deleted coffee entry
        deleted_coffee = self.storage.get_entry(coffee.id)

        # checking that the entry doesnt exist anymore
        self.assertIsNone(deleted_coffee)

    def test_invalid_inputs(self):
        # check that a neg price is rejected
        self.assertEqual(
            validate_entry("Vanilla Latte", "-5", 5, 1),
            "Please enter a valid non-negative price."
        )

        # check that an invalid rating is rejected
        self.assertEqual(
            validate_entry("Vanilla Latte", "6.50", 56, 1),
            "Rating must be between 1 and 5."
        )

        # check that an invalid roast level is rejected
        self.assertEqual(
            validate_entry("Vanilla Latte", "6.50", 5, 6),
            "Roast level must be between 1 and 5."
        )

    def test_data_persistence(self):
        # create and save a coffee entry
        coffee = CoffeeEntry(
            coffee_name="Eggnog Latte",
            entry_type="Cafe Drink",
            cafe_name="Starbucks",
            origin="Colombia",
            roast_level=2,
            price=7.50,
            rating=2,
            notes="Not smooth enough and too creamy."
        )

        self.storage.add_entry(coffee)

        # create a new storage instance to replicate restarting
        new_storage = CoffeeStorage(self.test_file)

        # retrieve the saved coffee entry
        saved_coffee = new_storage.get_entry(coffee.id)

        # checking that the coffee info was saved properly
        self.assertIsNotNone(saved_coffee)
        self.assertEqual(saved_coffee.coffee_name, "Eggnog Latte")
        self.assertEqual(saved_coffee.rating, 2)

    if __name__ == "__main__":
        unittest.main()
