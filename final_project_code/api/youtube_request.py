import os
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from config_secrets import YOUTUBE_CREDENTIALS


scopes = ["https://www.googleapis.com/auth/youtube.force-ssl"]
YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"

def get_video_id(query: str, session):
    os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

    params = {
        "part": "id",
        "maxResults": 10,
        "q": query,
        "type": "video",
        "key": YOUTUBE_CREDENTIALS.get("key"),
    }
    resp = session.get(YOUTUBE_SEARCH_URL, params=params, timeout=6.0)
    data = resp.json()
    print("Data: ",data)
    print("new: ", data['items'][0]['id']['videoId'])
    video_id_list = [
        data['items'][0]['id']['videoId'],
        data['items'][1]['id']['videoId'],
        data['items'][2]['id']['videoId'],
        data['items'][3]['id']['videoId'],
        data['items'][4]['id']['videoId'],
        data['items'][5]['id']['videoId'],
        data['items'][6]['id']['videoId'],
        data['items'][7]['id']['videoId'],
        data['items'][8]['id']['videoId'],
        data['items'][9]['id']['videoId']
    ]
    return video_id_list

def make_session() -> requests.Session:
    s = requests.Session()
    retries = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset(["GET", "POST"]),
    )
    adapter = HTTPAdapter(max_retries=retries, pool_connections=10, pool_maxsize=20)
    s.mount("https://", adapter)
    s.mount("http://", adapter)
    return s
