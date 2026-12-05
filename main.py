from tkinter import messagebox, ttk
import customtkinter as ctk
import tkinter as tk
from entry_form import EntryForm
from entry_details import EntryDetails
from storage import CoffeeStorage
from settings import WINDOW_WIDTH, WINDOW_HEIGHT, MAX_RATING


#colour palette
BACKGROUND = "#FAF7EF"
HEADER = "#EAE0D0"
BROWN = "#6B432E"
TEXT = "#29251F"
TOOLBAR = "#EFE4D3"

class CoffeeDiaryApp:
    def __init__(self):
#colour of the window
        self.window = ctk.CTk()
# Initialize storage to access saved coffee entries
        self.storage = CoffeeStorage()
        self.window.title("Coffee Tasting Diary")
        # Window dimensions imported from settings.py
        self.window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.window.configure(fg_color=BACKGROUND) 
# Outer border ---
        outer_frame = ctk.CTkFrame(
            master=self.window,
            fg_color=BACKGROUND,
            border_color="#C9B8A4",
            border_width=1,
            corner_radius=10
        )
        outer_frame.pack(fill="both", expand=True, padx=8, pady=8)

#Header frame(from CTK Frame-Arguments)
        header_frame = ctk.CTkFrame(
            master=outer_frame,
            height=50,
            fg_color=HEADER,
            corner_radius=8        
        )
        header_frame.pack(fill="x", padx=15, pady=10)

#Application title (from CTK Label-Arguments)
        title_label = ctk.CTkLabel(
            master=header_frame,
            text="Coffee Tasting Diary",
            font=("Arial", 18, "bold"),
            text_color=TEXT,
            fg_color="transparent",
            height=35,
            pady=5
        )
        title_label.pack(padx=15, pady=20)

###tool bar container ###
        #Toolbar frame(from CTK Frame-Arguments)
        toolbar_frame = ctk.CTkFrame(
            master=outer_frame,
            height=45,
            fg_color=TOOLBAR,
            corner_radius=8,
        )
        toolbar_frame.pack(fill="x", padx=15, pady=5)

         #New Entry button(from CTK Button-Arguments)
        new_entry_button = ctk.CTkButton(
            master=toolbar_frame,
            text="+ New Entry",
            fg_color=BROWN,
            text_color="#FFFFFF",
            font=("Arial", 11),
            corner_radius=8,
            command=self.open_entry
        )
        new_entry_button.pack(side="right", padx=10, pady=8)

        #File dropdownmenu (frame based menu example week9)
        file_button = tk.Menubutton(toolbar_frame, text="File")
        file_button.pack(side="left", padx=15, pady=8)
        file_menu = tk.Menu(file_button, tearoff=0)
        file_menu.add_command(label="New Entry", command=self.open_entry)
        file_menu.add_separator() 
        file_menu.add_command(label="Exit", command=self.quit_app)
        file_button.config(menu=file_menu)
        
###Tasting history container ###
        #Tasting history frame(from CTK Frame-Arguments)
        history_frame = ctk.CTkFrame(
            master=outer_frame,
            height=300,
            fg_color=BACKGROUND,
            corner_radius=8,
            border_width=1,
            border_color="#C9B8A4"
        )
        history_frame.pack(fill="both", expand=True, padx=15, pady=5)

        #Tasting history label --CTkLabel, Lecture 7.
        history_label = ctk.CTkLabel(
            master=history_frame,
            text="Tasting History",
            font=("Arial", 16, "bold"),
            text_color=TEXT,
            height=35,
            padx=15,
            pady=5
        )
        history_label.pack(anchor="w", padx=30, pady=10)

        # Ttk styling from lec 10 #
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview.Heading", background=HEADER)

        # Tasting history table (Lec 10/Lab 10, Exercise 2)
        self.tree = ttk.Treeview(
            history_frame,
            columns=("coffee_name", "rating"),
            show="headings",
            selectmode="browse",
            height=6
        )

        # Set up column headings (Lecture 10)
        self.tree.heading("coffee_name", text="Coffee Name")
        self.tree.heading("rating", text="Rating")

        # Set up column widths 
        self.tree.column("coffee_name", width=500, anchor="center")
        self.tree.column("rating", width=100, anchor="center")

        # Vertical scrollbar
        scrollbary = tk.Scrollbar(history_frame, orient="vertical")
        scrollbary.config(command=self.tree.yview)
        scrollbary.pack(side="right", fill="y", padx=5, pady=5)

        self.tree.configure(yscrollcommand=scrollbary.set)

        # Display the table
        self.tree.pack(expand=True, fill="both", padx=15, pady=10)


        # Display saved coffee entries from the CSV file
        self.refresh_table()

       
###Entry details container####
        #Entry details frame(from CTK Frame-Arguments)
        details_frame = ctk.CTkFrame(
            master=outer_frame,
            height=200,
            fg_color=HEADER,
            corner_radius=8
        )
        details_frame.pack(fill="x", padx=15, pady=10)

        #section title and detail display
        details_label = ctk.CTkLabel(
            master=details_frame,
            text="Entry Details",
            font=("Arial", 16, "bold"),
            text_color=TEXT,
            pady=5 #add padding om y-axis around the text so it doesnt get cut off#
        )
        details_label.pack(anchor="w", padx=15, pady=10)
        self.details = EntryDetails(details_frame)

        #Edit button (from CTKButton-Arguments)
        edit_button = ctk.CTkButton(
            master=details_frame,
            text="Edit",
            fg_color=BROWN,
            font=("Arial", 11),
            width=80,
            command=self.edit_selected
        )
        edit_button.pack(side="left", padx=10, pady=10)

        #Delete button 
        delete_button = ctk.CTkButton(
            master=details_frame,
            text="Delete",
            fg_color=BROWN,
            font=("Arial", 11),
            width=80,
            command=self.delete_selected
        )
        delete_button.pack(side="left", padx=10, pady=10)

##Table selection ###
        self.tree.bind("<<TreeviewSelect>>", self.select_coffee)

### Open entry form (connected to entry_form.py) ###
    def open_entry(self):
        print("New Entry button clicked")
        EntryForm(self.window, on_save=self.refresh_table)

### Refresh tasting history table ###
    def refresh_table(self):
        # Remove existing rows from the table
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Load saved coffee entries from the CSV file
        entries = self.storage.load_entries()

        # Add each saved entry to the table
        for entry in entries:
            self.tree.insert(
                "",
                "end",
                iid=entry.id,
                values=(entry.coffee_name, f"{entry.rating}/{MAX_RATING}")
            )
    #Event handling for edit button and delete button (connected to storage.py and entry_form.py)lec 8 ###
    def edit_selected(self):
        selected = self.tree.selection() #lec 10: treeview selection

        #check if coffee entry has been selected(lec 9, messagebox types-showwarining()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a coffee entry.")
            return

        # Get the ID of the selected coffee entry(lec 10: treeview item ID)
        entry_id = selected[0]

        # Retrieve the selected entry from storage.py
        entry = self.storage.get_entry(entry_id)

        #lec 9-messagebox.showerror() is used to display an error message if the entry is not found in storage
        if entry is None:
            messagebox.showerror("Error", "Could not find this coffee entry.")
            return

        # Open the form with the existing entry and refresh callback(lec 8-callback )
        EntryForm(self.window, entry=entry, on_save=self.refresh_table)
        print("Edit button clicked")

    #delet th selected coffee entry(lec8-event handling and button callback)
    def delete_selected(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("No Selection", "Please select a coffee entry.")
            return
        #confirm with users before deleting(lec9-messagebox -askyesno)
        answer = messagebox.askyesno(
            "Confirm Deletion",
            "Are you sure you want to delete this coffee entry?"
        )
        if not answer:
            return

        # Get the ID of the selected coffee entry(treeview item ID)
        entry_id = selected[0]

        # Delete the entry from storage.py
        self.storage.delete_entry(entry_id)

        # Refresh the tasting history table.py
        self.refresh_table()

        # Clear the deleted coffee's details
        self.details.clear_details()
        #show info (lec 9)
        messagebox.showinfo("Success", "Coffee entry deleted successfully.")


### confirm before exiting ###
    def quit_app(self):
        answer = messagebox.askokcancel(
            "Exit",
            "Do you want to exit the Coffee Tasting Diary?"
        )
        if answer: 
            self.window.destroy()


###Display selected coffee (connected to storage.py and entry_details.py) ###
    def select_coffee(self, event):
        selected = self.tree.selection()

        if selected:
            # Get the ID of the selected coffee entry
            entry_id = selected[0]

            # Retrieve the selected entry from storage
            entry = self.storage.get_entry(entry_id)

            if entry:
                self.details.show_details(entry)
            else:
                self.details.clear_details()
        else:
            self.details.clear_details()

### start the app ###
def main():
    app = CoffeeDiaryApp()
    app.window.mainloop()
main()
