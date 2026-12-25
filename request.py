
# this requests data and writes it to the JSON file
# ----------------------------------------------------

import requests
import json
def transportation_update():
    with open("pyinfo.json","r",encoding="utf-8") as locationjson:
        file = json.load(locationjson)
    emj = file["Emoji"]
    
    if file["Location"] == "Kein Standort":
        location = input(str("Standort eingeben -> "))
        preparedjson = {
    "Location" : location,
    "Emoji" : emj
}
        with open("pyinfo.json", "w", encoding="utf-8") as locationjson:
            json.dump(preparedjson, locationjson, indent=4)
    else: location = file["Location"]
    
    location=location.lower().strip()
    base_url = f"https://transport.opendata.ch/v1/stationboard?station={location}&limit=5"
    result = requests.get(base_url, timeout = 30).json()

    station = result["station"]["name"]
    stationboard = result["stationboard"]
    stop1 = stationboard[0]
    stop2 = stationboard[1]
    stop3 = stationboard[2]
    stop4 = stationboard[3]
    stop5 = stationboard[4]

    def _extract_data(stop, data):
        return stop[data]
        return data # I just realised I made this with no reason but its too late
    name1 = _extract_data(stop1, "category") + " " + str(_extract_data(stop1, "number"))
    name2 = _extract_data(stop2, "category") + " " + str(_extract_data(stop2, "number"))
    name3 = _extract_data(stop3, "category") + " " + str(_extract_data(stop3, "number"))
    name4 = _extract_data(stop4, "category") + " " + str(_extract_data(stop4, "number"))
    name5 = _extract_data(stop5, "category") + " " + str(_extract_data(stop5, "number"))

    cat_code1 = _extract_data(stop1, "categoryCode")
    cat_code2 = _extract_data(stop2, "categoryCode")
    cat_code3 = _extract_data(stop3, "categoryCode")
    cat_code4 = _extract_data(stop4, "categoryCode")
    cat_code5 = _extract_data(stop5, "categoryCode")

    destination1 = _extract_data(stop1, "to")
    destination2 = _extract_data(stop2, "to")
    destination3 = _extract_data(stop3, "to")
    destination4 = _extract_data(stop4, "to")
    destination5 = _extract_data(stop5, "to")

    stopdep1 = stop1["stop"]
    stopdep2 = stop2["stop"]
    stopdep3 = stop3["stop"]
    stopdep4 = stop4["stop"]
    stopdep5 = stop5["stop"]

    departure1 = _extract_data(stopdep1, "departureTimestamp")
    departure2 = _extract_data(stopdep2, "departureTimestamp")
    departure3 = _extract_data(stopdep3, "departureTimestamp")
    departure4 = _extract_data(stopdep4, "departureTimestamp")
    departure5 = _extract_data(stopdep5, "departureTimestamp")


    # ptdata = public transport data
    ptdata ={
    "location" : {
        "location" : location
    },
    "stop1": {
        "name": str(name1),
        "cat-code": str(cat_code1),
        "dest": str(destination1),
        "dep": str(departure1)
    },
    "stop2": {
        "name": str(name2),
        "cat-code": str(cat_code2),
        "dest": str(destination2),
        "dep": str(departure2)
    },
    "stop3": {
        "name": str(name3),
        "cat-code": str(cat_code3),
        "dest": str(destination3),
        "dep": str(departure3)
    },
    "stop4": {
        "name": str(name4),
        "cat-code": str(cat_code4),
        "dest": str(destination4),
        "dep": str(departure4)
    },
    "stop5": {
        "name": str(name5),
        "cat-code": str(cat_code5),
        "dest": str(destination5),
        "dep": str(departure5)
    }
}
    with open("haltestellen-daten.json", "w") as file:
        json.dump(ptdata,file,indent=4)
transportation_update()