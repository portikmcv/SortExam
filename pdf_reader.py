import pymupdf


def get_pdf_info(file_path):
    doc = pymupdf.open(file_path)

    try:
        return len(doc)
    finally:
        doc.close()


def extract_page_data(file_path, dpi=150):

    doc = pymupdf.open(file_path)

    try:
        pages_data = []

        for page in doc:

            pix = page.get_pixmap(
                dpi=dpi,
                alpha=False
            )

            page_data = {
                "text_data": page.get_text("dict"),
                "image": pix,
                "width": pix.width,
                "height": pix.height
            }

            pages_data.append(page_data)

        return pages_data

    finally:
        doc.close()