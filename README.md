# Computer Graphics and Image Processing

Six graphics exercises with keyboard input and eight OpenCV image programs. Each script runs independently.

[Open the notebook](CGIP_Lab.ipynb) · [Run in Google Colab](https://colab.research.google.com/github/Amalmm12/cgip/blob/main/CGIP_Lab.ipynb)

## Run locally

From the repository root, install the packages and choose a program.

```bash
python -m pip install -r requirements.txt
python section_a/a2_bresenham_line_drawing_algorithm.py
```

## A. Computer graphics

- [A1. DDA line drawing](section_a/a1_dda_line_drawing_algorithm.py)
- [A2. Bresenham line drawing](section_a/a2_bresenham_line_drawing_algorithm.py)
- [A3. Midpoint circle](section_a/a3_midpoint_circle_drawing_algorithm.py)
- [A4. 2D translation](section_a/a4_2d_object_translation.py)
- [A5. 2D rotation](section_a/a5_2d_object_rotation.py)
- [A6. 2D scaling](section_a/a6_2d_object_scaling.py)

Try line endpoints (2, 2) and (10, 6). For the circle, enter a centre and a nonnegative integer radius. The triangle programs show the original in dashed blue and the result in red.

## B. Image processing

Use an 8-bit photo named `image.jpg` in the working folder or change the path passed to `cv2.imread`. The notebook has an optional sample image cell. For example, from the repository root run

```bash
python section_b/b3_sobel_edge_detection.py
```

- [B1. Grayscale, binary and RGB](section_b/b1_rgb_grayscale_and_binary_image.py)
- [B2. Histogram and histogram equalization](section_b/b2_histogram_and_histogram_equalization.py)
- [B3. Sobel edge detection](section_b/b3_sobel_edge_detection.py)
- [B4. Prewitt edge detection](section_b/b4_prewitt_edge_detection.py)
- [B5. Laplacian sharpening](section_b/b5_laplacian_sharpening.py)
- [B7. Translation](section_b/b7_image_translation.py)
- [B8. Rotation](section_b/b8_image_rotation.py)
- [B9. Scaling](section_b/b9_image_scaling.py)

The numbering follows the lab sheet. This revision skips A7 and B6 and covers the Laplacian part of B5. OpenCV image coordinates start at the upper left, so a positive vertical translation moves the photo down.
