from sqlalchemy import func, cast, Date
from Models.WeatherDataModel import SessionLocal,WeatherData

def mean_temperature(city:str):
    session=SessionLocal()

    try:
        results = (
            session.query(
                cast(WeatherData.timestamp, Date).label("date"),
                func.avg(WeatherData.temperature).label("avg_temp")
            )
            .filter(WeatherData.city == city)
            .group_by(cast(WeatherData.timestamp, Date))
            .order_by("date")
            .all()
        )
        return results
    except Exception as e:
        print("Eroare la calculul mediei:", e)
    finally:
        session.close()