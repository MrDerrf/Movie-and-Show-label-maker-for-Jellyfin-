from pathlib import Path
import sys
Video_Extensions = [".mkv", ".mp4", ".avi"]
EPISODE_PATTERN = (r"S(\d{1,2})E(\d{1,2})")
MIN_EPISODE_SIZE = 5 * (1024 ** 3)
USE_TEST_LIBRARY = True
test_rips = "/home/mrderrf/test_rips"
real_rips = "/home/mrderrf/real_rips"
if USE_TEST_LIBRARY:
    rip_folder = test_rips
else:
    rip_folder = real_rips
if Path(rip_folder).exists() == False:
    print(f"Rip Folder not found at {rip_folder}")
    sys.exit()
To_be_labeled = []
for file in Path(rip_folder).rglob("*"):
    if file.suffix.lower() in Video_Extensions and file.stat().st_size >= MIN_EPISODE_SIZE:
        To_be_labeled.append((file.name, file.stat().st_size))
print(To_be_labeled)
