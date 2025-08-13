import cv2


# 1. Load image
image = cv2.imread("weld.jpg")

if image is None:
    print("Error: Could not load image.")
    exit()

# 2. Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 3. Apply Gaussian blur to reduce noise
blurred = cv2.GaussianBlur(gray, (5, 5), 0)

# 4. Apply Canny edge detection
edges = cv2.Canny(blurred, 50, 150)  # thresholds can be tuned

# 5. Show results
cv2.imshow("Original", image)
cv2.imshow("Edges", edges)

# Wait for a key press and close
cv2.waitKey(0)
cv2.destroyAllWindows()
