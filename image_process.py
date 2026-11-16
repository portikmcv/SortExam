import cv2
import numpy as np


def pixmap_to_image(pix):

    image = np.frombuffer(
        pix.samples,
        dtype=np.uint8
    )

    image = image.reshape(
        pix.height,
        pix.width,
        pix.n
    )

    if pix.n == 4:
        image = cv2.cvtColor(
            image,
            cv2.COLOR_RGBA2BGR
        )
    else:
        image = cv2.cvtColor(
            image,
            cv2.COLOR_RGB2BGR
        )

    return image


def crop_question(
    image,
    y_start,
    y_end
):

    img_h, img_w = image.shape[:2]

    crop_y1 = max(0, y_start - 10)
    crop_y2 = min(img_h, y_end)

    crop_x1 = int(img_w * 0.05)
    crop_x2 = int(img_w * 0.95)

    cropped = image[
        crop_y1:crop_y2,
        crop_x1:crop_x2
    ]

    return cropped