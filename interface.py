import tkinter as tk
import os
from tkinter import filedialog
from preview import show_preview
from processing import generate_file_artwork

filepath = "" # needs definition to avoid NameError in generate_button_clicked()

def select_file():
    """Allow the user to select a file using a file dialog."""

    global filepath

    filepath = filedialog.askopenfilename(title="Select a file")

    if filepath:
        filename = os.path.splitext(os.path.basename(filepath))[0]
        file_label.config(text=filename) # display filename now
        status_label.config(text="File selected successfully.")
    else:
        status_label.config(text="No file selected.")


def generate_button_clicked():
    """Handle the generate button."""

    if not filepath:
        status_label.config(text="Please select a file first.")
        return

    try:
        # Generate the artwork
        figure = generate_file_artwork(filepath)

        # Extract filename without extension
        filename = os.path.basename(filepath)

        # Display artwork in a new window
        show_preview(root, figure, filename)

        status_label.config(text="Artwork preview opened.")

    except FileNotFoundError as error:
        status_label.config(text=str(error))

    except PermissionError as error:
        status_label.config(text=str(error))

    except IsADirectoryError as error:
        status_label.config(text=str(error))

    except ValueError as error:
        status_label.config(text=str(error))

    except OSError as error:
        status_label.config(text=str(error))

    except Exception as error:
        status_label.config(text="Unexpected error: " + str(error))



def create_window():
    """Create main application window."""

    global file_label, status_label, root

    root = tk.Tk()
    root.title("Art Generator")
    root.geometry("500x400")
    root.resizable(0,0)

    title_label = tk.Label(root, text="--! art generator !--", font=("Arial", 24, "bold"))
    title_label.pack(pady=20)

    description_label = tk.Label(root, text="turn your files into abstract artwork.")
    description_label.pack(pady=20)

    select_button = tk.Button(root, text="Select File", command=select_file)
    select_button.pack(pady=10)

    file_label = tk.Label(root,text="No file selected")
    file_label.pack(pady=5)

    generate_button = tk.Button(root,text="Generate Artwork", command=generate_button_clicked)
    generate_button.pack(pady=20)

    status_label = tk.Label(root,text="Waiting for file selection...")
    status_label.pack(pady=30)

    root.mainloop()

