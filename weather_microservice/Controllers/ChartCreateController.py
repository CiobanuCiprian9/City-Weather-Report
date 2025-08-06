from collections import defaultdict

import matplotlib.pyplot as plt
from numpy import mean

from Controllers.DbController import select_from_db

def create_chart(city):
    start_date='2025-07-27'
    end_date='2025-08-05'

    temps_per_day = defaultdict(list)
    records=select_from_db(city,start_date,end_date)

    for record in records:
        day = record.timestamp.date()
        temps_per_day[day].append(record.temperature)

    days = []
    avg_temps = []

    for day in sorted(temps_per_day):
        avg_temp = mean(temps_per_day[day])
        days.append(day.strftime('%m-%d'))
        avg_temps.append(round(avg_temp, 1))

    plt.plot(days, avg_temps, marker='o', label='Line Chart')


    plt.xlabel('days')
    plt.ylabel('temperature')
    plt.title(city)

    plt.legend()

    plt.show()