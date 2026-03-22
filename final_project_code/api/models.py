from sqlalchemy import String, Integer, Float,  Text
from sqlalchemy.orm import DeclarativeBase, mapped_column
from pydantic import BaseModel
from pgvector.sqlalchemy import Vector


class Base(DeclarativeBase): 
    pass 
class Params(BaseModel): 
    genre: str
    valence: float
    energy: float
    danceability: float
    tempo: float
    acousticness: float 
    instrumentalness: float
    speechiness: float

class Song(Base): 
    __tablename__ = "songs"

    id = mapped_column(Integer, primary_key=True)
    artist_name = mapped_column(Text)
    track_name = mapped_column(Text)
    track_id = mapped_column(Text)
    popularity = mapped_column(Integer)
    year = mapped_column(Integer)
    genre = mapped_column(String(256)) 
    danceability = mapped_column(Float) 
    energy = mapped_column(Float) 
    key = mapped_column(Integer)
    loudness = mapped_column(Float)
    mode = mapped_column(Integer)
    speechiness = mapped_column(Float)
    acousticness = mapped_column(Float)
    instrumentalness = mapped_column(Float)
    liveness = mapped_column(Float) 
    valence = mapped_column(Float)
    tempo = mapped_column(Float) 
    duration_ms = mapped_column(Integer)
    time_signature = mapped_column(Integer)
    song_vector = mapped_column((Vector(7)))
