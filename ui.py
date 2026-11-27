
import customtkinter as ctk
from tkinter import filedialog, messagebox
from pathlib import Path
import threading
from exam_cropper import ExamCropper


class PDFProcessorUI:

    BG = "#101318"
    PANEL = "#191E27"
    CARD = "#202733"
    ORANGE = "#FA6B35"
    TEXT = "#F4F5F7"
    MUTED = "#929BAA"
    GREEN = "#39C98A"

    def __init__(self, root):
        self.root = root
        self.file_path = None
        self.is_processing = False

        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("dark-blue")

        self.root.title("PDF Processor")
        self.root.geometry("950x620")
        self.root.minsize(750, 550)
        self.root.configure(fg_color=self.BG)

        self.create_widgets()

    def create_widgets(self):

        # Main layout
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self.root,
            width=220,
            corner_radius=0,
            fg_color=self.PANEL
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="PDF PROCESSOR",
            font=("Arial", 20, "bold"),
            text_color=self.ORANGE
        ).pack(anchor="w", padx=25, pady=(35, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="DOCUMENT MANAGEMENT",
            font=("Arial", 9, "bold"),
            text_color=self.MUTED
        ).pack(anchor="w", padx=25, pady=(0, 40))

        ctk.CTkLabel(
            self.sidebar,
            text="WORKSPACE",
            font=("Arial", 11, "bold"),
            text_color=self.MUTED
        ).pack(anchor="w", padx=25, pady=(0, 12))

        self.sidebar_item(
            "▣   PDF Processor",
            active=True
        )

        ctk.CTkFrame(
            self.sidebar,
            height=2,
            fg_color="#303744"
        ).pack(fill="x", padx=20, pady=30)

        ctk.CTkLabel(
            self.sidebar,
            text="PROCESSING OUTPUT",
            font=("Arial", 10, "bold"),
            text_color=self.MUTED
        ).pack(anchor="w", padx=25)

        ctk.CTkLabel(
            self.sidebar,
            text="Output folder\n./output",
            font=("Arial", 12),
            text_color=self.TEXT,
            justify="left"
        ).pack(anchor="w", padx=25, pady=12)

        ctk.CTkLabel(
            self.sidebar,
            text="VERSION 1.0",
            font=("Arial", 10),
            text_color=self.MUTED
        ).pack(side="bottom", anchor="w", padx=25, pady=25)

        # Main content
        self.main = ctk.CTkFrame(
            self.root,
            fg_color=self.BG,
            corner_radius=0
        )
        self.main.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=35,
            pady=30
        )

        self.main.grid_columnconfigure(0, weight=1)

        # Header
        ctk.CTkLabel(
            self.main,
            text="Document Workspace",
            font=("Arial", 28, "bold"),
            text_color=self.TEXT
        ).grid(row=0, column=0, sticky="w")

        ctk.CTkLabel(
            self.main,
            text="Extract and crop questions from PDF documents.",
            font=("Arial", 13),
            text_color=self.MUTED
        ).grid(row=1, column=0, sticky="w", pady=(5, 30))

        # File selection card
        self.file_card = ctk.CTkFrame(
            self.main,
            fg_color=self.CARD,
            corner_radius=16
        )
        self.file_card.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )

        self.file_card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.file_card,
            text="01  /  SELECT DOCUMENT",
            font=("Arial", 11, "bold"),
            text_color=self.ORANGE
        ).grid(row=0, column=0, sticky="w", padx=25, pady=(22, 10))

        self.file_name = ctk.CTkLabel(
            self.file_card,
            text="No document selected",
            font=("Arial", 17, "bold"),
            text_color=self.TEXT,
            anchor="w"
        )
        self.file_name.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=25,
            pady=5
        )

        self.file_info = ctk.CTkLabel(
            self.file_card,
            text="Choose a PDF file to get started.",
            font=("Arial", 12),
            text_color=self.MUTED
        )
        self.file_info.grid(
            row=2,
            column=0,
            sticky="w",
            padx=25,
            pady=(0, 20)
        )

        self.select_button = ctk.CTkButton(
            self.file_card,
            text="Browse Files",
            width=130,
            height=38,
            corner_radius=8,
            fg_color="#303B4B",
            hover_color="#3C4B60",
            command=self.select_pdf
        )
        self.select_button.grid(
            row=1,
            column=1,
            rowspan=2,
            padx=25
        )

        # Processing card
        self.process_card = ctk.CTkFrame(
            self.main,
            fg_color=self.CARD,
            corner_radius=16
        )
        self.process_card.grid(
            row=3,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )
        self.process_card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.process_card,
            text="02  /  PROCESSING",
            font=("Arial", 11, "bold"),
            text_color=self.ORANGE
        ).grid(row=0, column=0, sticky="w", padx=25, pady=(22, 15))

        self.status_label = ctk.CTkLabel(
            self.process_card,
            text="Ready to process",
            font=("Arial", 15, "bold"),
            text_color=self.TEXT
        )
        self.status_label.grid(
            row=1,
            column=0,
            sticky="w",
            padx=25
        )

        self.progress_bar = ctk.CTkProgressBar(
            self.process_card,
            height=10,
            corner_radius=10,
            progress_color=self.ORANGE,
            fg_color="#343C49"
        )
        self.progress_bar.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=25,
            pady=(15, 5)
        )
        self.progress_bar.set(0)

        self.result_label = ctk.CTkLabel(
            self.process_card,
            text="Waiting for document...",
            font=("Arial", 12),
            text_color=self.MUTED
        )
        self.result_label.grid(
            row=3,
            column=0,
            sticky="w",
            padx=25,
            pady=(5, 22)
        )

        self.process_button = ctk.CTkButton(
            self.main,
            text="Start Processing",
            height=48,
            corner_radius=10,
            font=("Arial", 14, "bold"),
            fg_color=self.ORANGE,
            hover_color="#E95725",
            text_color="#FFFFFF",
            command=self.start_processing,
            state="disabled"
        )
        self.process_button.grid(
            row=4,
            column=0,
            sticky="ew"
        )

        ctk.CTkLabel(
            self.main,
            text="PDF Processor  •  Automated Question Cropping",
            font=("Arial", 10),
            text_color=self.MUTED
        ).grid(row=5, column=0, pady=20)

    def sidebar_item(self, text, active=False):
        color = "#303B4B" if active else self.PANEL

        ctk.CTkLabel(
            self.sidebar,
            text=text,
            font=("Arial", 13, "bold"),
            text_color=self.TEXT,
            fg_color=color,
            corner_radius=8,
            anchor="w",
            padx=15,
            height=40
        ).pack(fill="x", padx=15)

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

            self.file_name.configure(
                text=Path(file_path).name
            )

            self.file_info.configure(
                text=f"PDF Document  •  {page_count} pages"
            )

            self.status_label.configure(
                text="Ready to process",
                text_color=self.GREEN
            )

            self.result_label.configure(
                text="Document loaded successfully.",
                text_color=self.MUTED
            )

            self.progress_bar.set(0)
            self.process_button.configure(state="normal")

        except Exception as error:
            messagebox.showerror("File Error", str(error))

    def start_processing(self):

        if not self.file_path or self.is_processing:
            return

        self.is_processing = True

        self.process_button.configure(
            state="disabled",
            text="Processing..."
        )

        self.select_button.configure(state="disabled")

        self.status_label.configure(
            text="Processing document...",
            text_color=self.ORANGE
        )

        self.result_label.configure(
            text="Please wait while questions are being extracted."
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

        self.is_processing = False

        self.status_label.configure(
            text="Processing completed",
            text_color=self.GREEN
        )

        self.result_label.configure(
            text=f"Successfully cropped {total} questions.",
            text_color=self.GREEN
        )

        self.progress_bar.set(1)

        self.process_button.configure(
            state="normal",
            text="Process Again"
        )

        self.select_button.configure(state="normal")

    def processing_error(self, error):

        self.is_processing = False

        self.status_label.configure(
            text="Processing failed",
            text_color="#FF6868"
        )

        self.result_label.configure(
            text="An error occurred during processing.",
            text_color="#FF6868"
        )

        self.process_button.configure(
            state="normal",
            text="Try Again"
        )

        self.select_button.configure(state="normal")

        messagebox.showerror("Processing Error", error)
