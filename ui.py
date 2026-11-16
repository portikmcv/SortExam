
import customtkinter as ctk
from tkinter import filedialog, messagebox
from pathlib import Path
import threading
from exam_cropper import ExamCropper

from pdf_reader import extract_page_data
from text_parser import find_questions
from image_process import pixmap_to_image, crop_question


class PDFProcessorUI:

    def __init__(self, root):

        self.root = root
        self.file_path = None

        self.root.title("PDF Processor")
        self.root.geometry("800x550")
        self.root.minsize(650, 450)

        self.create_widgets()

    def create_widgets(self):

        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=25
        )

        self.title = ctk.CTkLabel(
            self.main_frame,
            text="PDF Processor",
            font=("Arial", 28, "bold")
        )
        self.title.pack(pady=(25, 10))

        self.description = ctk.CTkLabel(
            self.main_frame,
            text="Extract and crop questions from PDF"
        )
        self.description.pack(pady=5)

        self.select_button = ctk.CTkButton(
            self.main_frame,
            text="Select PDF",
            command=self.select_pdf
        )
        self.select_button.pack(pady=(25, 10))

        self.file_label = ctk.CTkLabel(
            self.main_frame,
            text="No file selected"
        )
        self.file_label.pack(pady=5)

        self.page_label = ctk.CTkLabel(
            self.main_frame,
            text="Pages: -"
        )
        self.page_label.pack(pady=5)

        self.process_button = ctk.CTkButton(
            self.main_frame,
            text="Process PDF",
            command=self.start_processing,
            state="disabled"
        )
        self.process_button.pack(pady=20)

        self.progress_bar = ctk.CTkProgressBar(
            self.main_frame
        )
        self.progress_bar.pack(
            fill="x",
            padx=60,
            pady=10
        )
        self.progress_bar.set(0)

        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="Waiting..."
        )
        self.status_label.pack(pady=10)

        self.result_label = ctk.CTkLabel(
            self.main_frame,
            text=""
        )
        self.result_label.pack(pady=5)

    def select_pdf(self):

        file_path = filedialog.askopenfilename(
            filetypes=[("PDF Files", "*.pdf")]
        )

        if not file_path:
            return

        try:
            from pdf_reader import get_pdf_info

            page_count = get_pdf_info(file_path)

            self.file_path = file_path

            self.file_label.configure(
                text=Path(file_path).name
            )

            self.page_label.configure(
                text=f"Pages: {page_count}"
            )

            self.process_button.configure(
                state="normal"
            )

            self.status_label.configure(
                text="PDF ready"
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error)
            )

    def start_processing(self):

        if not self.file_path:
            return

        self.process_button.configure(
            state="disabled"
        )

        self.select_button.configure(
            state="disabled"
        )

        self.status_label.configure(
            text="Processing..."
        )

        self.progress_bar.set(0)

        thread = threading.Thread(
            target=self.process_pdf,
            daemon=True
        )
        thread.start()

    
    def process_pdf(self):

        try:

            cropper = ExamCropper(
                pdf_path=self.file_path,
                output_dir="output",
                dpi=150
            )

            total = cropper.process(
                progress_callback=lambda value: self.root.after(
                    0,
                    lambda v=value: self.progress_bar.set(v)
                )
            )

            self.root.after(
                0,
                lambda: self.processing_finished(total)
            )

        except Exception as error:

            self.root.after(
                0,
                lambda e=str(error): self.processing_error(e)
            )


    def processing_finished(self, total):

        self.status_label.configure(
            text="Completed!"
        )

        self.result_label.configure(
            text=f"Successfully cropped {total} questions"
        )

        self.process_button.configure(
            state="normal"
        )

        self.select_button.configure(
            state="normal"
        )

    def processing_error(self, error):

        self.status_label.configure(
            text="Processing failed"
        )

        self.process_button.configure(
            state="normal"
        )

        self.select_button.configure(
            state="normal"
        )

        messagebox.showerror(
            "Processing Error",
            error
        )
