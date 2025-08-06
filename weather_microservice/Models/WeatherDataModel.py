from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class WeatherData(Base):
    __tablename__ = 'weather_data'

    id=Column(Integer,primary_key=True)
    city = Column(String, nullable=False)
    temperature = Column(Float, nullable=False)
    description=Column(String)
    humidity=Column(Integer)
    wind_speed=Column(Float)
    timestamp = Column(DateTime, default=datetime)

engine = create_engine('postgresql://postgres:password@localhost:5432/WeatherReports')
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)
