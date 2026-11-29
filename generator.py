import matplotlib.pyplot as plt

def generate_palette(analysis):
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


def save_artwork(figure, filepath):
    """Save the generated artwork as an image file."""

    figure.savefig(filepath)