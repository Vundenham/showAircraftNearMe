import requests
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
import time

# Set location here
myLat = 
myLon = 
url = "http://192.168.40.187/skyaware/data/aircraft.json"
deg = 0.7
# ublock_path = "/home/user/piAwareOverhead/ublock_origin-1.65.0.xpi" # Path for ublock origin .xpi for firefox

# Didn't know how else to get the tail number without too much effort other than an API
def get_tail_number(hexCode):
    url = f"https://opensky-network.org/api/metadata/aircraft/icao/{hexCode}"
    try:
        resp = requests.get(url, timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            return data.get('registration')
    except Exception as e:
        print(f"Error looking up tail number: {e}")
    return None

def displayAircraft(tailNumber):
    photoURL = f"https://www.flightaware.com/photos/aircraft/{tailNumber}"
    geckodriver_path = "/snap/bin/geckodriver"
    driver_service = webdriver.FirefoxService(executable_path=geckodriver_path)
    driver = webdriver.Firefox(service=driver_service)
    driver.get(photoURL)
    input("Press Enter to close...")
    driver.quit()

def main():
    try: # Get json from piaware
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print(f"Failed to fetch aircraft data: {e}")
        return

    # Parse json data for planes near our cordinates
    for plane in data.get("aircraft", []):
        lat = plane.get("lat")
        lon = plane.get("lon")
        hexCode = plane.get("hex")
        if lat is None or lon is None or hexCode is None:
            continue
        if abs(lat - myLat) <= deg and abs(lon - myLon) <= deg:
            tailNumber = get_tail_number(hexCode)
            print(f"Nearby plane: ICAO24: {hexCode} | Tail: {tailNumber if tailNumber else 'N/A'} | Lat: {lat}, Lon: {lon}")
            displayAircraft(tailNumber)

if __name__ == "__main__":
    main()