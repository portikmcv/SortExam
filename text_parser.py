import re


QUESTION_PATTERN = re.compile(
    r'^(?:ข้อที่|ข้อ)\s*(\d+)'
)


def find_questions(text_data, scale):

    questions = []

    for block in text_data.get("blocks", []):

        if "lines" not in block:
            continue

        for line in block["lines"]:

            line_text = "".join(
                span["text"]
                for span in line["spans"]
            ).strip()

            match = QUESTION_PATTERN.match(line_text)

            if match:

                question_number = int(match.group(1))

                y_top = int(
                    line["bbox"][1] * scale
                )

                questions.append({
                    "question_number": question_number,
                    "y_top": y_top
                })

    questions.sort(key=lambda x: x["y_top"])

    return questions