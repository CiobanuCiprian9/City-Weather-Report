import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import grpc
from concurrent import futures
from proto import weather_pb2 as pb2
from proto import weather_pb2_grpc as pb2_grpc
import requests
import os

from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

class WeatherService(pb2_grpc.WeatherServiceServicer):
    def GetWeather(self, request, context):
        city = request.city
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            response = requests.get(url)
            data = response.json()

            if response.status_code != 200:
                context.set_details(data.get("message", "API error"))
                context.set_code(grpc.StatusCode.NOT_FOUND)
                return pb2.WeatherResponse()

            weather_data = pb2.WeatherResponse(
                city=data["name"],
                temperature=data["main"]["temp"],
                description=data["weather"][0]["description"].capitalize(),
                humidity=data["main"]["humidity"],
                wind_speed=data["wind"]["speed"]
            )
            return weather_data

        except Exception as e:
            context.set_details(str(e))
            context.set_code(grpc.StatusCode.INTERNAL)
            return pb2.WeatherResponse()

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    pb2_grpc.add_WeatherServiceServicer_to_server(WeatherService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("gRPC Weather Server is running on port 50051...")
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
