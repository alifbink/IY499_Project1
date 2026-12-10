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
        minimum_size = minimum_size_slider.get()
        shapes_res = shapes_res_slider.get()

        # Generate the artwork
        figure = generate_file_artwork(filepath, minimum_size, shapes_res)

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
    global minimum_size_slider, shapes_res_slider

    root = tk.Tk()
    root.title("Art Generator")
    root.geometry("500x550")
    root.resizable(0,0)

    title_label = tk.Label(root, text="--! art generator !--", font=("Arial", 24, "bold"))
    title_label.pack(pady=20)

    description_label = tk.Label(root, text="turn your files into abstract artwork.")
    description_label.pack(pady=20)

    select_button = tk.Button(root, text="Select File", command=select_file)
    select_button.pack(pady=10)

    file_label = tk.Label(root,text="No file selected")
    file_label.pack(pady=5)

    # Default value is 15, with a range from 5 to 40.
    minimum_size_label = tk.Label(root, text="Minimum Shape Size: 15")
    minimum_size_label.pack(pady=(15, 0))

    minimum_size_slider = tk.Scale(root, from_=5, to=40, orient=tk.HORIZONTAL, length=300, resolution=5,
        command=lambda value: minimum_size_label.config(
            text="Minimum Shape Size: " + str(int(float(value)))
        )
    )
    minimum_size_slider.set(15)
    minimum_size_slider.pack()

    # Default value is 10, with a range from 5 to 30.
    shapes_res_label = tk.Label(root, text="Shape Resolution: 0.1")
    shapes_res_label.pack(pady=(15, 0))

    shapes_res_slider = tk.Scale(root, from_=5, to=30, orient=tk.HORIZONTAL, length=300, resolution=5,
        command=lambda value: shapes_res_label.config(
            text="Shape Resolution: " + f"{1/float(value):.2f}"
        )
    )
    shapes_res_slider.set(10)
    shapes_res_slider.pack()

    generate_button = tk.Button(root,text="Generate Artwork", command=generate_button_clicked)
    generate_button.pack(pady=20)

    status_label = tk.Label(root,text="Waiting for file selection...")
    status_label.pack(pady=30)

    root.mainloop()

