import tkinter as tk
from tkinter import filedialog

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from generator import save_artwork


def show_preview(root, figure, filename):
    """Display generated artwork in a separate window."""

    preview_window = tk.Toplevel(root)
    preview_window.title("Artwork Preview")
    preview_window.geometry("650x650")

    # Display the Matplotlib figure inside the Tkinter window
    canvas = FigureCanvasTkAgg(figure, master=preview_window)
    canvas.draw()

    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    # Status message
    status_label = tk.Label(preview_window, text="Artwork preview")
    status_label.pack(pady=5)

    def save_button_clicked():
        """Allow the user to choose where to save the artwork."""

        filepath = filedialog.asksaveasfilename(
            title="Save Artwork",
            initialfile=filename + "_artwork.png",
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")]
        )

        if not filepath:
            return

        try:
            save_artwork(figure, filepath)
            status_label.config(text="Artwork saved successfully.")

        except Exception as error:
            status_label.config(text="Error: " + str(error))

    save_button = tk.Button(preview_window, text="Save Artwork", command=save_button_clicked)
    save_button.pack(pady=10)