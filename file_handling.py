# file handling
    
def read_file(filepath):
    """Simple file reader that reads a file as raw bytes and returns the data."""

    try:
        with open(filepath, "rb") as file:
            data = file.read()

        return data

    except FileNotFoundError:
        raise FileNotFoundError("The selected file could not be found.")

    except PermissionError:
        raise PermissionError("You do not have permission to read this file.")

    except IsADirectoryError:
        raise IsADirectoryError("The selected path is a directory, not a file.")

    except OSError:
        raise OSError("An error occurred while reading the file.")

# analysers

def calculate_frequency(data):
    """Returns how frequently each byte occurs."""
    frequency = {}

    for byte in data:
        if byte in frequency:
            frequency[byte] += 1
        else:
            frequency[byte] = 1

    return frequency


def calculate_average(data):
    """Returns the average byte value."""
    if len(data) == 0:
        return 0

    return sum(data) / len(data)

def calculate_variation(data):
    """Returns the average difference between consecutive bytes."""
    if len(data) < 2:
        return 0

    total_difference = 0

    for i in range(len(data) - 1):
        difference = abs(data[i + 1] - data[i])
        total_difference += difference

    return total_difference / (len(data) - 1)

def find_dominant_bytes(frequency):
    """Find the most frequently occurring byte values."""
    sorted_bytes = sorted(frequency.items(), key=lambda item: item[1], reverse=True) 
    # .items() returns list of tuples (key, value), sorts highest to lowest using frequency of bytes

    return sorted_bytes

# connector to generator

def analyse_file(data):
    """Returns a dictionary of calculated frequency, average, variation and dominant byte(s) in file uploaded."""
    analysis = {
        "frequency": calculate_frequency(data),
        "average": calculate_average(data),
        "variation": calculate_variation(data)
    }

    analysis["dominant_bytes"] = find_dominant_bytes(analysis["frequency"])

    return analysis