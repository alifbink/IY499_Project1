import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, RegularPolygon

MINIMUM_SIZE = 15
SHAPES_RES = 10

def generate_palette(analysis):
    """Generate palette based on effects of analysis on rgb."""
    dominant_bytes = analysis["dominant_bytes"]
    palette = []

    for byte, _ in dominant_bytes:

        # here, % 256 ensures whatever is calculated is within 0-255
        # colour palette in matplotlib for rgb uses 0 to 1 for colour intensity
        red = (((byte * analysis["average"] * analysis["variation"])) % 256) / 256
        green = ((byte * analysis["average"]) % 256) / 256
        blue = ((byte * analysis["variation"]) % 256) / 256

        colour = (red, green, blue)
        palette.append(colour)

    # in case of no dominant bytes
    if len(palette) == 0:
        palette = [(1, 1, 1)]

    return palette

def draw_background(ax, palette):
    """Set background colour of the artwork."""

    ax.set_facecolor(palette[0])

def draw_patterns(ax, data, palette, analysis, minimum_size=MINIMUM_SIZE, shapes_res=SHAPES_RES):
    """Draw shapes using the file's byte values."""

    if len(data) == 0 or len(palette) == 0:
        return

    counter = int((analysis["dominant_bytes"][0][1])/shapes_res)
    print(f"Number of shapes with inverse resolution {shapes_res}: {counter}")

    if counter == 0 or analysis["variation"] == 0: # SAFEGUARD, IMPROVE LATER
        return

    for i in range(counter):
        byte = data[i % len(data)] # modulo len(data) ensures index from 0 to len(data) - 1

        x = data[(i + int(counter/analysis["variation"])) % len(data)] / 255 * 500
        y = data[(i + int(analysis["variation"]/counter)) % len(data)] / 255 * 500

        size = minimum_size + (byte / 255 * 40) + (analysis["variation"] / 255 * 40) # minimum shape size + extra variations

        colour = palette[i % len(palette)]

        if byte % 4 == 0:
            shape = Circle((x, y), size, color=colour, alpha=0.6)
        elif byte % 4 == 1:
            shape = Rectangle((x, y), size, size, color=colour, alpha=0.6)
        elif byte % 4 == 2:
            shape = RegularPolygon((x, y), 8, radius=size, color=colour, alpha=0.6)
        else:
            shape = RegularPolygon((x, y), 6, radius=size, color=colour, alpha=0.6)

        ax.add_patch(shape)


def generate_artwork(data, analysis, minimum_size=MINIMUM_SIZE, shapes_res=SHAPES_RES):
    """Generate the complete artwork from the uploaded file."""

    palette = generate_palette(analysis)

    figure, ax = plt.subplots(figsize=(5, 5), dpi=100) # **fig_kw in plt.subplots documentation -> passes to plt.figure

    draw_background(ax, palette)
    draw_patterns(ax, data, palette, analysis, minimum_size, shapes_res)

    ax.set_xlim(0, 500)
    ax.set_ylim(0, 500)
    ax.set_aspect("equal")
    ax.axis("off")

    return figure


def save_artwork(figure, filepath):
    """Save the generated artwork as a png image file."""

    figure.savefig(filepath, dpi=100, format="png")