# IY499_Project1 - Art Generator

The idea is to read a selected file as raw binary data, analyse the byte values it contains, and use those characteristics to influence an image made from colours and geometric shapes, with potential expansion towards more complex generative algorithms.

Project status: The file-reading and analysis functions, artwork-generation functions, and a basic Tkinter interface have been written. The complete workflow connecting the interface to the generator has not yet been implemented.

The planned workflow is:
    1. The user selects a file through the graphical interface.
    2. The prorgam reads the file as raw bytes.
    3. The program analyses the byte data.
    4. The analysis results and raw bytes are used to generate abstract
   artwork.
    5. The generated artwork is saved as a PNG image in an output folder.

The artwork is a visual representation of characteristics of the file's binary data. It does not attempt to interpret the meaning or original content of the file.

The intended project structure is:
art_generator/
│
├── main.py
├── interface.py
├── file_handling.py
├── generator.py
│
└── output/

Requirements
The project uses:
- Python 3
- Matplotlib
- Tkinter (usually included with standard Python installations)

The project also uses Python's standard-library modules where needed.

To install Matplotlib:
python -m pip install matplotlib

The complete application workflow is not yet connected, so the project is still under development and is not yet ready to be used as a finished application.