import customtkinter as ctk

# Colour palette (lecture 7
BACKGROUND = "#FAF7EF"
HEADER = "#EAE0D0"
BROWN = "#6B432E"
TEXT = "#29251F"

# Create the entry details section
class EntryDetails:
    def __init__(self, parent):
        self.name_label = ctk.CTkLabel(
            master=parent,
            text="No coffee selected",
            font=("Arial", 13, "bold"),
            text_color=TEXT
    )

        self.name_label.pack(anchor="w", padx=15, pady=5)

        self.info_frame = ctk.CTkFrame(master=parent, fg_color="transparent")    
        self.info_frame.pack(fill="x")

    ##coffee information labels CTKLabel --> Arguments and Lec 7
        self.cafe_label = ctk.CTkLabel(
            master=self.info_frame,
            text="Café: —",
            font=("Arial", 11),
            text_color=TEXT,
            pady=3
        )
        self.cafe_label.pack(side="left", padx=15)

        self.origin_label = ctk.CTkLabel(
            master=self.info_frame,
            text="Origin: —",
            font=("Arial", 11),
            text_color=TEXT,
            pady=3
        )
        self.origin_label.pack(side="left", padx=15)

        self.roast_label = ctk.CTkLabel(
            master=self.info_frame,
            text="Roast Level: —",
            font=("Arial", 11),
            text_color=TEXT,
            pady=3
        )
        self.roast_label.pack(side="left", padx=15)

        self.price_label = ctk.CTkLabel(
            master=self.info_frame,
            text="Price: —",
            font=("Arial", 11),
            text_color=TEXT,
            pady=3
        )
        self.price_label.pack(side="left", padx=15)

        self.rating_label = ctk.CTkLabel(
            master=self.info_frame,
            text="Rating: —",
            font=("Arial", 11),
            text_color=TEXT,
            pady=3
        )
        self.rating_label.pack(side="left", padx=15)


            # Tasting notes heading
        self.notes_heading = ctk.CTkLabel(
            master=parent,
            text="Tasting Notes",
            font=("Arial", 15, "bold"),
            text_color=TEXT,
            pady=5
        )
        self.notes_heading.pack(anchor="w", padx=15, pady=5)

        # Tasting notes content
        self.notes_label = ctk.CTkLabel(
            master=parent,
            text="No tasting notes to display.",
            font=("Arial", 10),
            text_color=TEXT,
            pady=3
        )
        self.notes_label.pack(anchor="w", padx=15)

        # Update selected coffee information
    def show_details(self,coffee):
        self.name_label.configure(text=coffee["coffee_name"])
        self.cafe_label.configure(text="Café: " + coffee["cafe_name"])
        self.origin_label.configure(text="Origin: " + coffee["origin"])
        self.roast_label.configure(text="Roast Level: " + str(coffee["roast_level"]))
        self.price_label.configure(text="Price: $" + str(coffee["price"]))
        self.rating_label.configure(text="Rating: " + str(coffee["rating"]) + "/5")
        self.notes_label.configure(text=coffee["notes"])

        # Clear coffee information
    def clear_details(self):
        self.name_label.configure(text="No coffee selected")
        self.cafe_label.configure(text="Café: —")
        self.origin_label.configure(text="Origin: —")
        self.roast_label.configure(text="Roast Level: —")
        self.price_label.configure(text="Price: —")
        self.rating_label.configure(text="Rating: —")
        self.notes_label.configure(text="No tasting notes to display.")

  