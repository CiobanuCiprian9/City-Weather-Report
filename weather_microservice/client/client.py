import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import grpc
from proto import weather_pb2 as pb2
from proto import weather_pb2_grpc as pb2_grpc
from Controllers.DbController import save_weather_to_db
from exceptions import no_city_found,server_not_running
from Controllers.ChartCreateController import create_chart

from Models.WeatherDataModel import init_db
init_db()

def run():
    with grpc.insecure_channel('localhost:50051') as channel:
        stub=pb2_grpc.WeatherServiceStub(channel)

        while True:
            city=input("\nEnter a city or type 'exit' to exit\n").strip()

            match(city):
                case 'exit':
                    break
                case _:
                    try:
                        response=stub.GetWeather(pb2.WeatherRequest(city=city))
                        save_weather_to_db(response.city, response.temperature,response.description,response.humidity,response.wind_speed)
                        print(response)
                        chart=input('\nDo you want to see the temperature chart of Iasi or London? Which one? - Type "no" if not!\n').strip()
                        match(chart):
                            case 'no':
                                continue
                            case _:
                                create_chart(chart)

                    except grpc.RpcError as e:
                        details=e.details()
                        code = e.code().name

                        if 'city not found' in details.lower():
                            no_city_found(city)
                        elif 'UNAVAILABLE' in code:
                            server_not_running()
                        else:
                            print(f'Error: {code} - {details}')

                        del details
                        del code




if __name__ == '__main__':
    run()