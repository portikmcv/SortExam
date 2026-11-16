
import os
import json
import cv2

from pdf_reader import extract_page_data
from text_parser import find_questions
from image_process import pixmap_to_image, crop_question


class ExamCropper:

    def __init__(self, pdf_path, output_dir="output", dpi=150):

        self.pdf_path = pdf_path
        self.output_dir = output_dir
        self.dpi = dpi
        self.scale = dpi / 72

        os.makedirs(self.output_dir, exist_ok=True)

    def process(self, progress_callback=None):

        pages = extract_page_data(
            self.pdf_path,
            self.dpi
        )

        metadata = []

        for page_index, page_data in enumerate(pages):

            image = pixmap_to_image(
                page_data["image"]
            )

            img_h = image.shape[0]

            questions = find_questions(
                page_data["text_data"],
                self.scale
            )

            footer_limit = int(img_h * 0.93)

            for i, question in enumerate(questions):

                y_start = question["y_top"]

                if i + 1 < len(questions):
                    y_end = questions[i + 1]["y_top"] - 10
                else:
                    y_end = footer_limit

                cropped = crop_question(
                    image,
                    y_start,
                    y_end
                )

                if cropped.size == 0:
                    continue

                q_num = question["question_number"]

                filename = (
                    f"page_{page_index + 1}"
                    f"_question_{q_num:02d}.png"
                )

                save_path = os.path.join(
                    self.output_dir,
                    filename
                )

                if cv2.imwrite(save_path, cropped):

                    metadata.append({
                        "question_number": q_num,
                        "page": page_index + 1,
                        "image_path": save_path
                    })

            if progress_callback:
                progress = (page_index + 1) / len(pages)
                progress_callback(progress)

        metadata_path = os.path.join(
            self.output_dir,
            "metadata.json"
        )

        with open(
            metadata_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                metadata,
                file,
                ensure_ascii=False,
                indent=2
            )

        return len(metadata)
