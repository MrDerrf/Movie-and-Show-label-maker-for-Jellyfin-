from pathlib import Path
import sys
import json
import requests
with open("secrets.json") as f:
    secrets = json.load(f)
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
show_to_label = input("Show name: ")
response = requests.get(
    "https://api.themoviedb.org/3/search/tv",
    params={"api_key": secrets["tmdb_api_key"], "query": show_to_label}
    )
if response.status_code != 200:
    print(f"TMDB request failed with status {response.status_code}")
    sys.exit()
search_data = response.json()
for number, show in enumerate(search_data["results"], start=1):
    print(f"{number} {show["name"]}, {show["first_air_date"][:4]} {show["vote_count"]}")
choice = int(input("Which one: "))
pick = choice - 1
chosen_show = search_data["results"][pick]
show_name = chosen_show["name"]
show_id = chosen_show["id"]
show_year = chosen_show["first_air_date"][:4]
season_pick = int(input("Which season: "))
response = requests.get(
    f"https://api.themoviedb.org/3/tv/{show_id}/season/{season_pick}",
    params={"api_key": secrets["tmdb_api_key"]},
)
if response.status_code != 200:
    print(f"TMDB request failed with status {response.status_code}")
    sys.exit()
season_data = response.json()
episodes = {}
for episode  in season_data["episodes"]:
    episodes[episode["episode_number"]] = episode["name"]
print(episodes)
