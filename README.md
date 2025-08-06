\# Weather Microservice — Python + gRPC + PostgreSQL



This project is a Python-based microservice that uses *gRPC* for communication between a client and a server. The client sends a city name, and the server returns weather data, which is stored in a *PostgreSQL* database. The user can also generate charts showing average daily temperatures.



---



\## Features



\- *Command-line client (CLI)* to input city names

\- *gRPC server* that retrieves weather data, via '*openweathermap*' *API*

\- Saves weather data to a *PostgreSQL* database using *SQLAlchemy*

\- Generates temperature charts using *Matplotlib*

\- Graceful error handling (e.g. invalid city, API failure)



---



\## Tech Stack



\- Python 3.10+

\- gRPC / Protocol Buffers

\- SQLAlchemy (ORM)

\- PostgreSQL

\- Matplotlib

\- Weather API or simulated data





