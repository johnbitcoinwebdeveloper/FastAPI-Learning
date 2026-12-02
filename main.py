from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Smart Aquaculture RAS Demo")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://ras.hocnailcoban.com"],
    allow_methods=["GET"],
)


@app.get("/sensors")
def get_sensors():
    return {
        "temperature": 26.2,
        "oxygen": 7.1,
        "ph": 7.3,
        "nh3": 0.03,
        "no2": 0.02,
        "salinity": 0.1,
    }
