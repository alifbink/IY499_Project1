from file_handling import read_file, analyse_file
from generator import generate_artwork, save_artwork


def generate_file_artwork(filepath):
    """Read, analyse and generate artwork from the selected file."""

    # Read the selected file
    data = read_file(filepath)

    # Check whether the file contains any data
    if len(data) == 0:
        raise ValueError("The selected file is empty.")

    # Analyse the file
    analysis = analyse_file(data)

    # Generate the artwork
    figure = generate_artwork(data, analysis)


    # Save the artwork
    save_artwork(figure, output_path)

    return 0
