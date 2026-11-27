# ExamCropper

**A Python desktop application for automatically extracting individual exam questions from PDF documents.**

ExamCropper is a desktop tool designed to simplify the process of separating exam questions from PDF files into individual image files.

Instead of manually cropping each question, the application analyzes the PDF's text layer to identify question numbers and uses their positions to automatically crop the corresponding regions.

## Features

- **PDF Processing** - Open and process PDF documents.
- **Question Detection** - Detect question numbers using text extraction and regular expressions.
- **Automatic Cropping** - Identify question boundaries using text coordinates and crop each question into a separate image.
- **Graphical User Interface** - Simple desktop interface built with CustomTkinter.
- **Progress Tracking** - Display processing progress while extracting questions.
- **Metadata Export** - Save extracted question information in a JSON file.

## How It Works

1. **Load PDF** - Select a PDF file through the graphical interface.
2. **Extract Text** - Use PyMuPDF to extract text and its bounding-box coordinates.
3. **Detect Questions** - Identify question numbers using regular expressions.
4. **Determine Boundaries** - Calculate cropping regions based on the vertical positions of detected questions.
5. **Crop Images** - Use OpenCV to extract individual questions.
6. **Export Results** - Save the cropped images and metadata.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyMuPDF | PDF text extraction and page rendering |
| OpenCV | Image processing and cropping |
| NumPy | Image array processing |
| CustomTkinter | Graphical user interface |
| JSON | Metadata storage |

## Project Structure

```text
ExamCropper/
│
├── main.py
├── ui.py
├── exam_cropper.py
├── pdf_reader.py
├── text_parser.py
├── image_process.py
│
└── output/
    ├── page_1_question_1.png
    ├── page_1_question_2.png
    └── metadata.json
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd ExamCropper
```

Install dependencies:

```bash
pip install pymupdf opencv-python numpy customtkinter regex
```

## Usage

Run the application:

```bash
python main.py
```

1. Select a PDF file.
2. Check the selected file and page count.
3. Click the Process button.
4. Wait for the processing to complete.
5. Find the extracted images in the output folder.

## Output

The application exports each detected question as an individual PNG image.

It also generates `metadata.json`, containing information such as:

- Question number
- Source page
- Output image path

## Limitations

- Currently supports PDFs containing an extractable text layer.
- Scanned PDFs and image-only documents are not supported.
- Question detection depends on the text format and question numbering.
- OCR-based detection is not currently implemented.

## Project Status

**Development Status: Functional Prototype**

This project was developed to explore PDF text extraction, coordinate-based image processing, regular expressions, and desktop application development using Python.

