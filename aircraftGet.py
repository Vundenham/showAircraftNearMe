from bs4 import BeautifulSoup
import requests
import json

url = "http://192.168.40.187/skyaware/data/aircraft.json"
myLat = 
myLon = 
deg = 0.06

response = requests.get(url)
data = response.json()

for plane in data.get("aircraft", []):
    lat = plane.get("lat")
    lon = plane.get("lon")
    flight = plane.get("flight", "").strip() # flight value often has trailing whitespace
    if lat is None or lon is None: # skip any planes with no lat or lon
        continue
    if abs(lat - myLat) <= deg and abs(lon - myLon) <= deg:
        flight = plane.get("flight", "").strip() or plane.get("hex")
        print(f"Nearby plane: {flight} | Lat: {lat}, Lon: {lon}")
