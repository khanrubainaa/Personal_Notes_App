import json
import os

# Class to store note details
class Note:
    def __init__(self, note_id, title, text):
        self.note_id = note_id
        self.title = title
        self.text = text

    # Convert note object into dictionary
    def to_dict(self):
        return {
            "note_id": self.note_id,
            "title": self.title,
            "text": self.text
        }

    # Display note details
    def display(self):
        print("\nNote ID:", self.note_id)
        print("Title:", self.title)
        print("Text:", self.text)


# JSON file name
FILE_NAME = "notes.json"

# List to store note objects
notes = []


# Load notes from JSON file
def load_notes():
    global notes

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

            notes = [
                Note(item["note_id"], item["title"], item["text"])
                for item in data
            ]

        except (json.JSONDecodeError, KeyError, TypeError):
            print("Error reading notes file. Starting with an empty list.")
            notes = []

    else:
        notes = []


# Save notes to JSON file
def save_notes():
    with open(FILE_NAME, "w") as file:
        data = [note.to_dict() for note in notes]
        json.dump(data, file, indent=4)


# Add a new note
def add_note():
    title = input("Enter note title: ").strip()
    text = input("Enter note text: ").strip()

    if not title or not text:
        print("Title and text cannot be empty.")
        return

    if notes:
        note_id = max(note.note_id for note in notes) + 1
    else:
        note_id = 1

    new_note = Note(note_id, title, text)
    notes.append(new_note)

    save_notes()
    print("Note added successfully!")


# View all notes
def view_notes():
    if not notes:
        print("No notes available.")
        return

    print("\n===== ALL NOTES =====")

    for note in notes:
        note.display()


# Search notes by title word
def search_note():
    keyword = input("Enter a word to search in the title: ").strip().lower()

    if not keyword:
        print("Please enter a search word.")
        return

    found_notes = [
        note for note in notes
        if keyword in note.title.lower()
    ]

    if found_notes:
        print("\n===== SEARCH RESULTS =====")

        for note in found_notes:
            note.display()
    else:
        print("No matching notes found.")


# Delete a note
def delete_note():
    try:
        note_id = int(input("Enter the Note ID to delete: "))

        for note in notes:
            if note.note_id == note_id:
                notes.remove(note)
                save_notes()
                print("Note deleted successfully!")
                return

        print("Note ID not found.")

    except ValueError:
        print("Please enter a valid numeric ID.")


# Main menu
def main():
    load_notes()

    while True:
        print("\n===== PERSONAL NOTES APP =====")
        print("1. Add Note")
        print("2. View All Notes")
        print("3. Search Note")
        print("4. Delete Note")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_note()

            elif choice == 2:
                view_notes()

            elif choice == 3:
                search_note()

            elif choice == 4:
                delete_note()

            elif choice == 5:
                save_notes()
                print("Notes saved. Exiting the application.")
                break

            else:
                print("Invalid choice. Please select from 1 to 5.")

        except ValueError:
            print("Invalid input. Please enter a number.")


# Start the application
if __name__ == "__main__":
    main()
