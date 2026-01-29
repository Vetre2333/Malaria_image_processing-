# Malaria Parasite Detection Using Image Processing

## 📌 Project Overview

This project implements a **classical image processing approach** for detecting **red blood cells (RBCs)** and **malaria parasites** in microscopic blood smear images using **Python and OpenCV**.

The goal is to segment:

* **Red Blood Cells (RBCs)**
* **Malaria parasites inside RBCs**

and produce a **colour-coded output image** that visually highlights these regions.

This project is intended for **academic learning, research experimentation, and demonstration of computer vision skills**, not for clinical diagnosis.

---

## 🧠 Methodology

The pipeline follows these steps:

1. **Image Loading**
   Reads all blood smear images from an input directory.

2. **Pre-processing**

   * Convert images to grayscale
   * Apply Gaussian blur to reduce noise

3. **Edge Detection**

   * Canny edge detection to identify cell boundaries

4. **Red Blood Cell Detection**

   * Morphological closing using an elliptical structuring element
   * Flood-fill technique to fill RBC regions

5. **Parasite Detection**

   * Adaptive thresholding
   * Morphological opening to remove noise
   * Parasite detection constrained **inside RBC regions only**

6. **Colour Coding Output**

   * Background → **Blue**
   * RBCs → **Red**
   * Parasites → **Yellow**

---

## 📂 Project Structure

```
Detection-of-Malarial-Parasite-in-Blood-Using-Image-Processing/
│
├── image processing.py        # Main processing script
├── README.md                  # Project documentation
├── malaria_jpeg/              # Input images (ignored in git)
├── malaria_output/            # Output images (ignored in git)
└── .gitignore
```

---

## ⚙️ Requirements

* Python **3.11 or 3.12** (recommended)
* OpenCV
* NumPy

Install dependencies using:

```bash
pip install opencv-python numpy
```

---

## ▶️ How to Run

1. Place your blood smear images in the input folder:

```
C:\Users\User\Desktop\malaria_jpeg
```

2. Run the script:

```bash
python "image processing.py"
```

3. Processed images will be saved to:

```
C:\Users\User\Desktop\malaria_output
```

---

## 🧪 Sample Output

* **Blue** → Background
* **Red** → Red Blood Cells
* **Yellow** → Malaria Parasites

(Example images can be added here)

---

## ⚠️ Limitations

* Classical image processing only (no deep learning)
* Sensitive to image quality and lighting conditions
* Not suitable for real-world medical diagnosis

---

## 🚀 Future Improvements

* Use **CNNs / Deep Learning** for higher accuracy
* Add parasite counting and severity classification
* Improve robustness to illumination and staining variations
* Create a GUI or web interface

---

## 👤 Author

**Mathews Trevor Ouma**
Electrical & Electronics Engineering
GitHub: [https://github.com/vetre2333](https://github.com/vetre2333)

---

## 📜 Disclaimer

This project is for **educational and research purposes only**. It must not be used for clinical diagnosis or medical decision-making.
