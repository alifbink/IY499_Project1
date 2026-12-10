art generator.

GitHub Repository URL  
The source code for this project is available on GitHub: https://github.com/alifbink/IY499_Project1

Identification
- Name: Alif Bin Khorshed Ahmed
- P-number: P535818
- Course code: IY499

Declaration of Own Work  
I confirm that this assignment is my own work.
Where I have referred to academic sources, I have provided proper in-text citations and included the sources in the final reference list.

Introduction  
"art generator." is a Python application that converts the raw binary data of a user-selected file into abstract digital artwork. It uses Tkinter to provide a graphical user interface and Matplotlib to generate and display the artwork.

The application reads files as bytes rather than interpreting their contents according to their file formats. It analyses the byte values and uses the results to influence the colours, positions, sizes and types of geometric shapes in the generated image.

The main functionality of the app includes:  
- File selection and reading: Allows the user to select a file and reads its contents in binary mode.
- Byte analysis: Calculates byte frequencies, the average byte value, and the average absolute difference between consecutive bytes. It also sorts byte values by frequency to identify the most common values.
- Artwork generation and saving: Uses the raw bytes and analysis results to generate abstract artwork containing circles, rectangles and regular polygons. The user can preview the result and save it as a PNG image.

Installation
To run the app locally:
1. Make sure Python 3.x is installed.
2. Install Matplotlib:
   python -m pip install matplotlib
3. Tkinter is used for the graphical interface. It is included with many standard Python installations. On some Linux systems, it may need to be installed separately through the operating system's package manager.
No requirements.txt file is currently included in the project. Matplotlib is the external Python dependency; the other imported modules are part of Python's standard library or included with the standard Python installation.

How to Run the App
1. Open a terminal or command prompt in the PixelForge project folder.
2. Run the main script:
   python main.py
3. Use the application:
   - Press Select File button and choose a file from your computer.
   - Press Generate Artwork button to analyse the selected file and create an image.
   - The artwork appears in the preview window.
   - Press Save Artwork button to choose a location and save the image as a PNG file.

App Elements
- Main application window: The Tkinter window containing the application title, description, file-selection button, selected filename, generation button and status message.
- File selection: Opens a file dialog so the user can choose the file to process.
- Artwork preview window: Displays the generated Matplotlib figure. The same preview window is reused when another artwork is generated to save memory resources.
- Save Artwork button: Opens a save dialog and saves the currently displayed artwork as a PNG image.
- Status messages: Inform the user about file selection, generation and errors. The preview window also displays a save confirmation or save error.

Libraries Used
- Tkinter (tkinter and tkinter.filedialog): Creates the graphical interface and provides file-selection and save dialogs.
- Matplotlib (matplotlib.pyplot): Creates the artwork figure, draws the background and geometric shapes, and saves the image.
- Matplotlib patches (Circle, Rectangle, RegularPolygon): Provide the geometric shapes used in the artwork.
- Matplotlib Tk backend (FigureCanvasTkAgg): Embeds the Matplotlib figure inside the Tkinter preview window.
- Python standard libraries: Provides the language's built-in file handling and data-processing functionality.

Project Structure  
art_generator/  
├── main.py             # Entry point; launches the application  
├── interface.py        # Main Tkinter window and user interactions  
├── file_handling.py    # Reads files and analyses their byte data  
├── processing.py       # Coordinates reading, analysis and generation  
├── generator.py        # Creates the colour palette and geometric artwork  
├── preview.py          # Displays artwork and handles saving  
└── README.md           # Project documentation  

Testing  
The following test scenarios were used to check the application. They describe expected behaviour and were marked as completed only after the tests had actually been performed.

Valid cases
- Select a normal text file and generate an artwork preview.
- Select an image or document file and confirm that it is processed as raw binary data, regardless of its extension.
- Generate artwork more than once and confirm that the existing preview window updates with the new image.
- Save an artwork as a PNG file and check that the saved image can be opened.
- Select a different file after generating an image and confirm that the application can generate another preview.

Invalid cases
- Click Generate Artwork without selecting a file. The application should display a message asking the user to select a file first.
- Select an empty file. The application should report that the selected file is empty rather than attempting to generate artwork.
- Select a file that cannot be read, for example because access is denied or the file is unavailable. The application should display an error rather than terminate unexpectedly.
- Cancel the file-selection or save dialog. The application should remain open and usable.
- Attempt to save to a location where writing is not permitted. The application should display an error.

Edge and boundary cases
- Use a very small file to check how the generator behaves when byte frequencies are low.
- Use a file containing repeated identical byte values to check the zero-variation safeguard.
- Use a large file to observe processing time and memory use.
- Use files containing a wide range of byte values to check that generated RGB colour components remain within Matplotlib's valid range.
- Generate and save several artworks in succession to check that the preview continues to display the current figure correctly.

References
- Python documentation – Tkinter: https://docs.python.org/3/library/tkinter.html
- Python documentation – File and directory access (os.path): https://docs.python.org/3/library/os.path.html
- Matplotlib documentation: https://matplotlib.org/stable/
- Matplotlib documentation – Patches: https://matplotlib.org/stable/api/patches.html
- Matplotlib documentation – Embedding in Tk: https://matplotlib.org/stable/gallery/user_interfaces/embedding_in_tk_sgskip.html
The documentation links above are references for the Python and Matplotlib libraries used in the project. 

Project Limitations
- This art generator analyses files as raw bytes. It does not interpret the original meaning or structure of text, images, documents or other file formats.
- The artwork is an experimental visualisation of byte-level characteristics. The palette and shape calculations are design choices, not established methods for interpreting file contents.
- Files with identical or very low byte variation may produce limited artwork because the current generator includes a safeguard for zero variation.
- The artwork uses random positioning, so repeated generations from the same file may have different arrangements.
- Very large files may take longer to read, analyse and process.
