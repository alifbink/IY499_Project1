from file_handling import read_file, analyse_file
from generator import generate_artwork


def generate_file_artwork(filepath, minimum_size, shapes_res):
    """Read, analyse and generate artwork from a file."""

    data = read_file(filepath)

    if len(data) == 0:
        raise ValueError("The selected file is empty.")

    analysis = analyse_file(data)

    figure = generate_artwork(data, analysis, minimum_size, shapes_res)

    return figure