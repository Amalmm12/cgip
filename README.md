# Computer Graphics and Image Processing

Six graphics exercises with keyboard input and eight OpenCV image programs. Each script runs independently.

[Open the notebook](CGIP_Lab.ipynb) · [Run in Google Colab](https://colab.research.google.com/github/Amalmm12/cgip/blob/main/CGIP_Lab.ipynb)

## Programs

All 14 scripts are in the repository root. The question numbers match the lab sheet.

- [A1. DDA line drawing](a1_dda_line_drawing_algorithm.py)
- [A2. Bresenham line drawing](a2_bresenham_line_drawing_algorithm.py)
- [A3. Midpoint circle](a3_midpoint_circle_drawing_algorithm.py)
- [A4. 2D translation](a4_2d_object_translation.py)
- [A5. 2D rotation](a5_2d_object_rotation.py)
- [A6. 2D scaling](a6_2d_object_scaling.py)
- [B1. Grayscale, binary and RGB](b1_rgb_grayscale_and_binary_image.py)
- [B2. Histogram and histogram equalization](b2_histogram_and_histogram_equalization.py)
- [B3. Sobel edge detection](b3_sobel_edge_detection.py)
- [B4. Prewitt edge detection](b4_prewitt_edge_detection.py)
- [B5. Laplacian sharpening](b5_laplacian_sharpening.py)
- [B7. Image Translation](b7_image_translation.py)
- [B8. Image Rotation](b8_image_rotation.py)
- [B9. Image Scaling](b9_image_scaling.py)

## Run locally

From the repository root, install the packages and run a script.

```bash
python -m pip install -r requirements.txt
python a2_bresenham_line_drawing_algorithm.py
```

For line drawing, try endpoints (2, 2) and (10, 6). For the circle, enter a centre and a nonnegative integer radius. The triangle programs show the original in dashed blue and the result in red.

For the OpenCV programs, put an 8-bit photo named `image.jpg` in the working folder or change the path passed to `cv2.imread`. The notebook also has an optional sample photo. To try Sobel edge detection, run

```bash
python b3_sobel_edge_detection.py
```

OpenCV image coordinates start at the upper left, so a positive vertical translation moves the photo down.
