import tkinter as tk
from tkinter import filedialog
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from generator import save_artwork
import matplotlib.pyplot as plt

preview_window = None
canvas = None
status_label = None
current_figure = None
current_filename = ""

def show_preview(root, figure, filename):
    """Display or update the artwork preview."""

    global preview_window, canvas, status_label, current_figure, current_filename

    previous_figure = current_figure
    current_figure = figure
    current_filename = filename

    # Create the preview window if it doesn't exist
    if (preview_window is None) or (not preview_window.winfo_exists()):

        preview_window = tk.Toplevel(root)
        preview_window.title("Artwork Preview")
        preview_window.geometry("650x650")
        preview_window.minsize(650, 650)

        status_label = tk.Label(preview_window, text="--! artwork !--")
        status_label.pack(pady=5)

        def save_button_clicked():
            """Save the currently displayed artwork."""

            filepath = filedialog.asksaveasfilename(
                title="Save Artwork",
                initialfile=current_filename + "_artwork.png",
                defaultextension=".png",
                filetypes=[("PNG Image", "*.png")]
            )

            if not filepath:
                return

            try:
                save_artwork(current_figure, filepath)
                status_label.config(text="Artwork saved successfully.")

            except PermissionError:
                status_label.config(text="You do not have permission to save here.")

            except OSError:
                status_label.config(text="An error occurred while saving the artwork.")

            except Exception as error:
                status_label.config(text="Unexpected error: " + str(error))

        save_button = tk.Button(
            preview_window,
            text="Save Artwork",
            command=save_button_clicked
        )
        save_button.pack(pady=10)

    else:
        # Remove the previous Matplotlib canvas
        canvas.get_tk_widget().destroy()

        # Close the previous figure
        if previous_figure is not None:
            plt.close(previous_figure)

        status_label.config(text="new artwork generated.")

    # Create a new canvas for the current figure
    canvas = FigureCanvasTkAgg(figure, master=preview_window)
    canvas.draw()

    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

