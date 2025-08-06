from datetime import datetime

from Models.WeatherDataModel import SessionLocal, WeatherData

def save_weather_to_db(city,temperature,description,humidity,wind_speed):
    session=SessionLocal()

    try:
        new_entry=WeatherData(
            city=city,
            temperature=temperature,
            description=description,
            humidity=humidity,
            wind_speed=wind_speed,
            timestamp=datetime.now()
        )
        session.add(new_entry)
        session.commit()
    except Exception as e:
        print("DB error",e)
    finally:
        session.close()

def select_from_db(city,start_date,end_date):
    session = SessionLocal()
    records = (
        session.query(WeatherData)
        .filter(WeatherData.city == city)
        .filter(WeatherData.timestamp >= start_date)
        .filter(WeatherData.timestamp <= end_date)
        .all()
    )
    session.close()

    return records