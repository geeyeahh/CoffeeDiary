import tkinter as tk
from tkinter import messagebox, ttk
from validation import validate_entry
from coffee import CoffeeEntry
from storage import CoffeeStorage
from settings import ENTRY_TYPES, MIN_RATING, MAX_RATING, MIN_ROAST, MAX_ROAST

#makes class that holds coffee entry form
class EntryForm:
    #it initialises the form and also make optional existing coffee entry!
    def __init__(self, parent, entry=None, on_save=None):
        # initializing storage to save coffee entries to the CSV file
        self.storage = CoffeeStorage()
        # Lecture 10 what it does is make a separate window for the form
        self.window = tk.Toplevel(parent)
        #change the window title. It depends on if there's an already existing entry or if there's a new one
        self.window.title("Add tasting" if entry is None else "Edit tasting")
        #the background colour for window
        self.window.configure(bg="#FAF7EF")
        # taught lecture 7 and makes a frame that takes all the form widgets and holds them
        self.frame = tk.Frame(self.window, bg="#FAF7EF")
        #also lecture 7 and it centres the frame and lots horizontal and vertical spacing is added
        self.frame.pack(expand=True, padx=20, pady=20)
        #just stores the already existing entry if there was one already provided
        self.entry = entry
        # learned lab 8 basically setting the starting rating to 3
        self.rating = (MIN_RATING + MAX_RATING) // 2
        # learned lecture 11 and StringVar stores the coffee type that was selected
        self.entry_type = tk.StringVar(self.window, value=ENTRY_TYPES[0])
        #also shown lecture 11! and IntVar makes the roast level into integer and stores it
        self.roast_level = tk.IntVar(self.window, value=(MIN_ROAST + MAX_ROAST) // 2)
        # Store the callback to refresh the main screen after saving
        self.on_save = on_save

        #shown lecture 7 and makes heading. It is stretched across both the columns

        tk.Label(self.frame, text="Coffee Tasting", font=("Arial", 16, "bold"),
                 bg="#EAE0D0").grid(row=0, column=0, columnspan=2, sticky="ew", pady=10)

        # also shown lecture 10 and what this does is an input field to put the coffee name in
        self.coffee_name = self.make_field("Coffee name", 1)
        #makes a input field to show where coffee was purchased at
        self.cafe_name = self.make_field("Purchased at", 2)
        #a input field for where the beans originated from
        self.origin = self.make_field("Bean origin", 3)
        #input field for what the price is but in Canadian dollars
        self.price = self.make_field("Price (CAD)", 4)

        #makes a label for the coffee type dropdown

        self.make_label("Entry type", 5)
        # makes dropdown menu! with two diff options and stores it in entry_type variable
        tk.OptionMenu(self.frame, self.entry_type, *ENTRY_TYPES).grid(row=5, column=1, sticky="ew")

        # Lecture 10 slide 33 identifies the level of roast for coffee beans and stores in roast_level variable
        self.make_label("Roast level", 6)
        #tk.Scale makes a slider that stores value in roast_level variable and is horizontal that ranges from 1 to 5
        tk.Scale(self.frame, from_=MIN_ROAST, to=MAX_ROAST, orient=tk.HORIZONTAL,
                 variable=self.roast_level, bg="#FAF7EF").grid(row=6, column=1, sticky="ew")

        # Lecture 12 and make text box for tasting notes and store in notes variable :)
        self.make_label("Tasting notes", 7)
        #this is just a text box that wide 30 characters, 5 lines high and the font is 11 Arial
        self.notes = tk.Text(self.frame, width=30, height=5, font=("Arial", 11))
        #this is just the grid position for the notes text box and adds padding side to side
        self.notes.grid(row=7, column=1, padx=10, pady=8)

        # pretty similar to the counter exercise from lab 8
        self.make_label("Personal rating", 8)
        #tk.Frame makes frame to groups and button labels and bg is same as rest of form
        rating_frame = tk.Frame(self.frame, bg="#FAF7EF")
        #rating form is in row 8 column 1 and with lil padding on top/ bottom
        rating_frame.grid(row=8, column=1, pady=8)
        #make minus button calls and decrease_rating func when clicked and on the left side of frame!
        tk.Button(rating_frame, text="-", command=self.decrease_rating).pack(side=tk.LEFT)
        #make label that display starting rating of 3 out of 5 and bg the same as rest of form
        self.rating_label = tk.Label(rating_frame, text=f"{self.rating} / {MAX_RATING}", bg="#FAF7EF")
        self.rating_label.pack(side=tk.LEFT, padx=10)
        #make plus button calls and increase_rating func when clicked on!! and is on the left side of frame
        tk.Button(rating_frame, text="+", command=self.increase_rating).pack(side=tk.LEFT)

        #was taught lec 10 and 12
        # this helps avoid custom foreground/background conflicts on macOS and was pretty useful actually
        tk.Button(self.frame, text="Cancel", command=self.cancel_entry).grid(row=9, column=0, pady=15)
        #self.frame is the parent of the button and when you click it it calls the save_entry func and is in row 9 col 1 and padded
        ttk.Button(self.frame, text="Save entry", command=self.save_entry).grid(row=9, column=1, pady=15)
        #if there's no entry then it will just make new entry but if there a entry then will load the existing entry into the form
        if entry is not None:
            self.load_entry(entry)

    # taught lec 7 mostly bout grid positions labels by row and column
    def make_label(self, text, row):
        #sticky means the label will be aligned to left side of the cell and I learned this from lec 7 about padding and padx
        tk.Label(self.frame, text=text, font=("Arial", 11), bg="#FAF7EF",
                 fg="#29251F").grid(row=row, column=0, sticky="w", padx=10, pady=5)

    # Return the Entry widget so its value can be read later
    def make_field(self, text, row):
        #self.make_label is a func that makes label and takes in text and row and makes label for input field
        self.make_label(text, row)
        #tk.Entry makes input field and width is 30 and font is 11 Arial and it is in row col 1 and padded
        field = tk.Entry(self.frame, width=30, font=("Arial", 11))
        field.grid(row=row, column=1, padx=10, pady=5)
        return field

    # Lab 8 counter exercise and it is update a number and refresh its label
    def increase_rating(self):
        if self.rating < MAX_RATING:
            self.rating += 1
        self.rating_label.config(text=f"{self.rating} / {MAX_RATING}")

    # Keep the rating within the allowed range of 1 to 5
    def decrease_rating(self):
        if self.rating > MIN_RATING:
            self.rating -= 1
        #what this means is it will update label and show the new rating and out of 5
        self.rating_label.config(text=f"{self.rating} / {MAX_RATING}")

    def load_entry(self, entry):
        # Lecture 10 and it from an existing entry and load into the form fields
        # this dictionary is used to map the form fields to corresponding keys
        for field, value in [
            (self.coffee_name, entry.coffee_name),
            (self.cafe_name, entry.cafe_name),
            (self.origin, entry.origin),
            (self.price, entry.price)
        ]:
            #field.delete (0,tk.END) mean delete all the text in the input field
            field.delete(0, tk.END)
            #convert value to string and inserts it into field
            field.insert(0, str(value))
        self.entry_type.set(entry.entry_type)
        #set slider to the roast level saved previously
        self.roast_level.set(entry.roast_level)
        #set slider to the rating saved previously
        self.rating = int(entry.rating)
        #this config is used to update the label that show the rating and out of 5
        self.rating_label.config(text=f"{self.rating} / {MAX_RATING}")
        #this deletes all text in the notes text box
        self.notes.delete("1.0", tk.END)
        self.notes.insert("1.0", entry.notes)

    def save_entry(self):
        # Lecture 10 and shows how to validate data separately and display errors in the view
        name = self.coffee_name.get().strip()
        price = self.price.get()
        roast = self.roast_level.get()

        # Retrieve additional fields using the existing get() method
        cafe = self.cafe_name.get().strip()
        origin = self.origin.get().strip()
        notes = self.notes.get("1.0", "end-1c").strip()

        # Lecture 8: Input validation concepts
        # Adapted from the group's existing validation function
        error = validate_entry(name, price, self.rating, roast, cafe, origin, notes)
        if error != "":
            messagebox.showerror("Invalid entry", error, parent=self.window)
            return

        data = {"coffee_name": name, "entry_type": self.entry_type.get(),
        "cafe_name": cafe, "origin": origin,
        "roast_level": roast, "price": float(price), "rating": self.rating,
        "notes": notes}
        # Create a CoffeeEntry object using the validated form data
        if self.entry is not None:
            # Keep the original ID when updating an existing entry
            data["id"] = self.entry.id
            entry = CoffeeEntry(**data)
            self.storage.update_entry(entry)
        else:
            # Create a new entry if no existing entry was provided
            entry = CoffeeEntry(**data)
            self.storage.add_entry(entry)
        # Refresh the main screen if a callback was provided
        if self.on_save:
            self.on_save()

        print(data)
        messagebox.showinfo("Success", "Coffee entry saved!", parent=self.window)
        self.window.destroy()

    # Close the form without saving.
    def cancel_entry(self):
        self.window.destroy()
