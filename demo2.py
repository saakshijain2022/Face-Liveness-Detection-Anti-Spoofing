import cv2
import numpy as np
from sklearn.mixture import GaussianMixture
import os


# --- Step 1: Read video and convert to frames ---
def video_to_frames(video_path):
    cap = cv2.VideoCapture(video_path)
    frames = []
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)
    cap.release()
    return frames

# --- Step 2: Apply GMM for segmentation ---
def apply_gmm(frame, n_components=2):
    # Reshape frame to 2D
    reshaped = frame.reshape(-1, 3)
    gmm = GaussianMixture(n_components=n_components, covariance_type='tied', random_state=42)
    gmm.fit(reshaped)

    labels = gmm.predict(reshaped)
    segmented = gmm.means_[labels].reshape(frame.shape).astype(np.uint8)
    
    # Access μ (means) and σ (standard deviation from covariances)
    means = gmm.means_
    sigma = np.sqrt(np.diag(gmm.covariances_)) if gmm.covariance_type == 'tied' else np.sqrt(gmm.covariances_)

    return segmented, means, sigma

# --- Step 3: Blob Detection ---
def detect_blobs(segmented_frame):
    gray = cv2.cvtColor(segmented_frame, cv2.COLOR_BGR2GRAY)
    # Set up SimpleBlobDetector parameters
    params = cv2.SimpleBlobDetector_Params()
    params.filterByArea = True
    params.minArea = 500

    detector = cv2.SimpleBlobDetector_create(params)
    keypoints = detector.detect(gray)

    # Draw detected blobs as red circles
    output_frame = cv2.drawKeypoints(segmented_frame, keypoints, np.array([]), (0, 0, 255),
                                     cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
    return output_frame, keypoints

# --- Step 4: Display result ---
def display_result(frame, output_frame):
    cv2.imshow('Original Frame', frame)
    cv2.imshow('Segmented and Detected Frame', output_frame)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

video_path = r'C:\Users\ashut\OneDrive\Desktop\Biometrics_project\Face-Liveness-Detection-Anti-Spoofing-Web-App-main\test_video.mp4'


# Check if video file exists
if not os.path.exists(video_path):
    print(f"Error: File '{video_path}' not found.")
    exit()

frames = video_to_frames(video_path)

if not frames:
    print("Error: No frames extracted. Check if the video can be read correctly.")
    exit()

# Process the first frame
first_frame = frames[0]

segmented_frame, means, sigma = apply_gmm(first_frame)
print("Means (μ):", means)
print("Standard Deviations (σ):", sigma)

output_frame, keypoints = detect_blobs(segmented_frame)
display_result(first_frame, output_frame)