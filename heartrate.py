import random
import time
import importlib.util
import os
import requests
import discordrpc
from discordrpc import Activity, StatusDisplay
from discordrpc import button

# get config
if os.path.exists("./config.py"):
    spec = importlib.util.spec_from_file_location("config", "./config.py")
    config = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(config)
else:
    print("Config file is missing! Please make sure config.py is next to the executable.")
    sys.exit()
dying = 0
heartrate_old = 999 # just set this initially so that its not null
rpc = discordrpc.RPC(app_id=config.discord_appid,output=False)
buttons = [
    button("Source Code", "https://github.com/uncreativeCultist/aphrodite"),
]
print("Aphrodite is running! <3")
while True:
    dying = dying + 1
    r = requests.get("https://dev.pulsoid.net/api/v1/data/heart_rate/latest?response_mode=text_plain_only_heart_rate", headers={"Authorization":f"Bearer {config.pulsoid_auth}"})
    heartrate = r.text
    if heartrate != heartrate_old:
        heartrate_new = heartrate
        heartrate_old = heartrate
        if config.title != 'default':
            rpc.set_activity(
                  name=f"{config.title}",
                  state="This is a live feed of my heartrate!",
                  details=(f"💗 {heartrate_new} BPM"),
                  act_type=Activity.Watching,
                  large_image="aphrodite",
                  buttons=buttons
            )
        else:
            rpc.set_activity(
                  state="This is a live feed of my heartrate!",
                  details=(f"💗 {heartrate_new} BPM"),
                  act_type=Activity.Watching,
                  status_type=StatusDisplay.Details,
                  large_image="aphrodite",
                  buttons=buttons
            )
        dying = 0
    elif dying > 10:
        heartrate_new = heartrate
        heartrate_old = heartrate
        if config.title != 'default':
            rpc.set_activity(
                  name=f"{config.title}",
                  state="This is a live feed of my heartrate!",
                  details=(f"💗 {heartrate_new} BPM"),
                  act_type=Activity.Watching,
                  large_image="aphrodite",
                  buttons=buttons
            )
        else:
            rpc.set_activity(
                  state="This is a live feed of my heartrate!",
                  details=(f"💗 0 BPM"),
                  act_type=Activity.Watching,
                  status_type=StatusDisplay.Details,
                  large_image="aphrodite",
                  buttons=buttons
            )
    time.sleep(1)
