class CoffeeEntry:
    def __init__(self, coffee_name, entry_type, cafe_name, origin,
                 roast_level, price, rating, notes="", id=""):
        self.id = id
        self.coffee_name = coffee_name
        self.entry_type = entry_type
        self.cafe_name = cafe_name
        self.origin = origin
        self.roast_level = roast_level
        self.price = price
        self.rating = rating
        self.notes = notes

    def to_dict(self):
        """Return the entry as one CSV row."""
        return {
            "id": self.id,
            "coffee_name": self.coffee_name,
            "entry_type": self.entry_type,
            "cafe_name": self.cafe_name,
            "origin": self.origin,
            "roast_level": self.roast_level,
            "price": self.price,
            "rating": self.rating,
            "notes": self.notes
        }
