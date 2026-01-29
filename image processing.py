import cv2
import numpy as np
import os

# =====================================
# PATHS
# =====================================
INPUT_DIR = r"C:\Users\User\Desktop\malaria_jpeg"
OUTPUT_DIR = r"C:\Users\User\Desktop\malaria_output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# =====================================
# PROCESS EACH IMAGE
# =====================================
for filename in os.listdir(INPUT_DIR):

    if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
        continue

    img_path = os.path.join(INPUT_DIR, filename)
    img = cv2.imread(img_path)

    if img is None:
        print(f"❌ Could not read {filename}")
        continue

    # ---------------------------------
    # 1. GRAYSCALE + SMOOTHING
    # ---------------------------------
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    # ---------------------------------
    # 2. CANNY EDGE DETECTION
    # ---------------------------------
    edges = cv2.Canny(gray, 40, 120)

    # ---------------------------------
    # 3. RBC DETECTION (DISK STRUCTURE)
    # ---------------------------------
    se_rbc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))
    rbc_edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, se_rbc)

    # Fill RBC regions (MATLAB imfill)
    rbc_fill = rbc_edges.copy()
    h, w = rbc_fill.shape
    mask = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(rbc_fill, mask, (0, 0), 255)
    rbc_mask = cv2.bitwise_not(rbc_fill)

    # ---------------------------------
    # 4. PARASITE DETECTION (ELLIPSE)
    # ---------------------------------
    parasite_thresh = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        19,
        6
    )

    se_para = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    parasite_clean = cv2.morphologyEx(
        parasite_thresh,
        cv2.MORPH_OPEN,
        se_para
    )

    # Parasites must lie inside RBCs
    parasite_mask = cv2.bitwise_and(parasite_clean, rbc_mask)

    # ---------------------------------
    # 5. FINAL COLOUR ASSIGNMENT
    # ---------------------------------
    result = np.zeros_like(img)

    # Background → BLUE
    result[:] = (255, 0, 0)

    # RBCs → RED
    result[rbc_mask > 0] = (0, 0, 255)

    # Parasites → YELLOW
    result[parasite_mask > 0] = (0, 255, 255)

    # ---------------------------------
    # SAVE OUTPUT
    # ---------------------------------
    out_path = os.path.join(OUTPUT_DIR, filename)
    cv2.imwrite(out_path, result)

    print(f"✅ Processed: {filename}")

print("\n🎉 ALL IMAGES PROCESSED SUCCESSFULLY")
