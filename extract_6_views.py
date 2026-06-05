import cv2
import py360convert
import os

video_path = "insta360_video.mp4"
output_folder = "dataset_6views"

os.makedirs(output_folder, exist_ok=True)

video = cv2.VideoCapture(video_path)

if not video.isOpened():
    print("ERROR: Could not open video.")
    print("Make sure insta360_video.mp4 is in the same folder as this script.")
    exit()

fps = video.get(cv2.CAP_PROP_FPS)
total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))

print(f"FPS: {fps}")
print(f"Total frames: {total_frames}")

frame_interval = 30
frame_num = 0
saved_num = 0

views = {
    "front": 0,
    "front_right": 60,
    "right": 120,
    "back": 180,
    "left": 240,
    "front_left": 300
}

while True:
    ret, frame = video.read()

    if not ret:
        break

    if frame_num % frame_interval == 0:

        for view_name, angle in views.items():

            view_img = py360convert.e2p(
                frame,
                fov_deg=75,
                u_deg=angle,
                v_deg=0,
                out_hw=(1536, 1536)
            )

            filename = os.path.join(
                output_folder,
                f"{view_name}_{saved_num:05d}.png"
            )

            cv2.imwrite(filename, view_img)

        print(f"Saved 6-view set {saved_num}")

        saved_num += 1

    frame_num += 1

video.release()

print("Finished.")
print(f"Saved {saved_num} sets of 6 views.")