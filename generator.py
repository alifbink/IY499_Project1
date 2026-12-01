import matplotlib.pyplot as plt

def generate_palette(analysis):
    """Generate palette based on effects of analysis on rgb."""
    dominant_bytes = analysis["dominant_bytes"]
    palette = []

    for byte, frequency in dominant_bytes:

        # here, % 256 ensures whatever is calculated is within 0-255
        # color palette in matplotlib for rgb uses 0 to 255 the same as 0 to 1 in floating points
        red = ((byte * analysis["frequency"]) % 256) / 255
        green = ((byte * analysis["average"]) % 256) / 255
        blue = ((byte * analysis["variation"]) % 256) / 255

        colour = (red, green, blue)
        palette.append(colour)

    # in case of no dominant bytes
    if len(palette) == 0:
        palette = [(1, 1, 1)]

    return palette

def draw_background(ax, palette):
    """Set background colour of the artwork."""

    ax.set_facecolor(palette[0])


def generate_artwork(data, analysis):
    """Generate the complete artwork from the uploaded file."""

    palette = generate_palette(analysis)

    figure, ax = plt.subplots(figsize=(5, 5), dpi=100) # **fig_kw in plt.subplots documentation -> passes to plt.figure

    draw_background(ax, palette)

    ax.set_xlim(0, 500)
    ax.set_ylim(0, 500)
    ax.set_aspect("equal")
    ax.axis("off")

    return figure


def save_artwork(figure, filepath):
    """Save the generated artwork as a png image file."""

    figure.savefig(filepath, dpi=100, format="png")