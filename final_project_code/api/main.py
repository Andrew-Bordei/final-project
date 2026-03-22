from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import requests
from config_secrets import DB_PASSWORD
from models import Params
from youtube_request import get_video_id, make_session
from database import Database, get_database
import time


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

youtube_session: Optional[requests.Session] = None

@app.on_event("startup")
def startup_event():
    global youtube_session
    youtube_session = make_session()

def get_youtube_session() -> requests.Session:
    if youtube_session is None:
        return make_session()
    return youtube_session

@app.post("/")
def recommend_song(params: Params, database: Database=Depends(get_database), session: requests.Session = Depends(get_youtube_session)): 
    "Recommends a song to the user"
    start = time.time()

    user_data = [
        params.valence, 
        params.energy, 
        params.danceability, 
        params.tempo, 
        params.acousticness, 
        params.instrumentalness, 
        params.speechiness
    ]

    song_data = database.get_song_data(user_data)
    data = {
        "artist": song_data[0].artist_name, 
        "track": song_data[0].track_name
    }

    video = get_video_id(
        f"{song_data[0].artist_name} {song_data[0].track_name} {song_data[0].year} official",
        session
    )
    end = time.time()

    print(f"Execution time: {end - start:.6f} seconds")
    return {
        "data": data,
        "video": video
    }
