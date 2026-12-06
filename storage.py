import csv
from pathlib import Path
from uuid import uuid4

from coffee import CoffeeEntry
from settings import CSV_FILE, CSV_COLUMNS


CSV_PATH = Path(__file__).with_name(CSV_FILE)

FIELD_NAMES = [
    "id", "coffee_name", "entry_type", "cafe_name", "origin",
    "roast_level", "price", "rating", "notes"
]


class CoffeeStorage:
    def __init__(self, file_path=CSV_PATH):
        self.file_path = Path(file_path)

        if not self.file_path.exists():
            self._save_entries([])

    def load_entries(self):
        """Read all coffee entries from the CSV file."""
        entries = []

        with self.file_path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                entry = CoffeeEntry(
                    coffee_name=row["coffee_name"],
                    entry_type=row["entry_type"],
                    cafe_name=row["cafe_name"],
                    origin=row["origin"],
                    roast_level=int(row["roast_level"]),
                    price=float(row["price"]),
                    rating=int(row["rating"]),
                    notes=row["notes"],
                    id=row["id"]
                )
                entries.append(entry)

        return entries

    def _save_entries(self, entries):
        """Write the header and all entries to the CSV file."""
        with self.file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_COLUMNS)
            writer.writeheader()

            for entry in entries:
                writer.writerow(entry.to_dict())

    def add_entry(self, entry):
        """Give a new entry an ID and save it."""
        entry.id = uuid4().hex

        with self.file_path.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_COLUMNS)
            writer.writerow(entry.to_dict())

        return entry

    def get_entry(self, entry_id):
        """Find one entry by its ID."""
        for entry in self.load_entries():
            if entry.id == entry_id:
                return entry

        return None

    def update_entry(self, updated_entry):
        """Replace the entry with the same ID."""
        entries = self.load_entries()

        for index, entry in enumerate(entries):
            if entry.id == updated_entry.id:
                entries[index] = updated_entry
                self._save_entries(entries)
                return True

        return False

    def delete_entry(self, entry_id):
        """Delete the entry with the given ID."""
        entries = self.load_entries()

        for entry in entries:
            if entry.id == entry_id:
                entries.remove(entry)
                self._save_entries(entries)
                return True

        return False

if __name__ == "__main__":
    print(CoffeeStorage().load_entries())
