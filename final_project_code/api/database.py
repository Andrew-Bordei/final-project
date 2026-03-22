from sqlalchemy import create_engine, select, bindparam
from sqlalchemy.orm import Session
from pgvector.sqlalchemy import Vector
import random 
from config_secrets import DB_SECRETS
from models import Song


class Database: 
    def __init__(self, host: str, password: str, database: str, port: int) -> None:
        self.database_url = f"postgresql+psycopg2://{host}:{password}@localhost:{port}/{database}"
        self.engine = create_engine(
            self.database_url, 
            echo=True
        )
        self.session = Session(self.engine)

    def get_random_song(self): 
        data = {}
        rand_id = str(random.randrange(1, 10000))

        statement = select(Song).limit(500)
        data = self.session.execute(statement).scalars().all()
        return data
    
    def get_song_data(self, user_vector: list[float]):
        statement = select(Song).order_by(
            Song.song_vector.op("<=>")(
                    bindparam("vec", value=user_vector, type_=Vector(7))
                )
            ).limit(1)
        data = self.session.execute(statement).scalars().all()
        return data
    
def get_database() -> Database: 
    return Database( 
        DB_SECRETS["host"],
        DB_SECRETS["password"],
        DB_SECRETS["database"],
        DB_SECRETS["port"]
    )
