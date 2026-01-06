import cv2
from tqdm import tqdm
import os

# Pfad zum Video
video_path = r"E:\Miscellaneous\Beni_Privat\Rennrad\Rennrad-Video.mp4"

# Ausgabeverzeichnis für die Frames
output_dir = r"E:\Miscellaneous\Beni_Privat\Rennrad\frames"
os.makedirs(output_dir, exist_ok=True)

# Video laden
cap = cv2.VideoCapture(video_path)

# Gesamtanzahl der Frames abfragen (für tqdm)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# Frame Extraktion
for i in tqdm(range(total_frames), desc="Extrahiere Frames"):
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imwrite(os.path.join(output_dir, f"frame_{i:06d}.jpg"), frame)

cap.release()
print("Fertig! Frames wurden gespeichert in:", os.path.abspath(output_dir))
