# This file reads the data JSON and prints the dashboard
# ----------------------------------------------------
from datetime import datetime
import json
import os
import time

def update():

    with open("pyinfo.json","r",encoding="utf-8") as emojijson:
        file = json.load(emojijson)
    loc = file["Location"]
    
    if file["Emoji"] == "kd":
        clear_term = False
        emoji = input(str("Emoji? bool: True | False -> "))
        emoji = emoji.capitalize()
        emoji = emoji.strip().capitalize()
        preparedjson = {
    "Location" : loc,
    "Emoji" : emoji
}
        with open("pyinfo.json", "w", encoding="utf-8") as emojijson:
            json.dump(preparedjson, emojijson, indent=4)
    else: 
        emoji = file["Emoji"]
        emoji = emoji.strip().capitalize()
        clear_term = True
    with open("haltestellen-daten.json", "r" , encoding="utf-8") as file:
        data = json.load(file)

    with open("icons.json", "r" , encoding="utf-8") as file:
        icons = json.load(file)

    if emoji == "True":
        icons = icons["emojis"]
    else:
        icons = icons["icons"]

    remaining = (int(data["stop1"]["dep"]) - time.time()) / 60
    location = data["location"]["location"]
    location = location[0].upper() + location[1:].lower()
    if clear_term:
        os.system("cls" if os.name == "nt" else "clear")
    print(f"SBB Dashboard for {location}")
    print("------------------------------------")
    print(f"{icons[data['stop1']['cat-code']]} | {data['stop1']['name']} | To: {data['stop1']['dest']} | In {max(0, int((int(data['stop1']['dep']) - time.time()) / 60))} min")
    print(f"{icons[data['stop2']['cat-code']]} | {data['stop2']['name']} | To: {data['stop2']['dest']} | In {max(0, int((int(data['stop2']['dep']) - time.time()) / 60))} min")
    print(f"{icons[data['stop3']['cat-code']]} | {data['stop3']['name']} | To: {data['stop3']['dest']} | In {max(0, int((int(data['stop3']['dep']) - time.time()) / 60))} min")
    print(f"{icons[data['stop4']['cat-code']]} | {data['stop4']['name']} | To: {data['stop4']['dest']} | In {max(0, int((int(data['stop4']['dep']) - time.time()) / 60))} min")
    print(f"{icons[data['stop5']['cat-code']]} | {data['stop5']['name']} | To: {data['stop5']['dest']} | In {max(0, int((int(data['stop5']['dep']) - time.time()) / 60))} min")

update()
