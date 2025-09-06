import sqlalchemy
from sqlalchemy.orm import sessionmaker

from config import *
from models import *

DSN = f'postgresql://{login}:{password}@localhost:5432/{db}'
engine = sqlalchemy.create_engine(DSN)

create_tables(engine)

Session = sessionmaker(bind=engine)
session = Session()
