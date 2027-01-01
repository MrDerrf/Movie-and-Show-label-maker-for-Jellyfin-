import requests
import json

with open("secrets.json") as f:
    secrets = json.load(f)
response = requests.get(
    "https://api.themoviedb.org/3/search/tv",
    params={"api_key": secrets["tmdb_api_key"], "query": "twilight zone"}
)
data = response.json()
print(data)
