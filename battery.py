import json
import subprocess

def get_battery_status():
    result = subprocess.run(['termux-battery-status'], stdout=subprocess.PIPE)
    battery_status = json.loads(result.stdout.decode('utf-8'))
    return battery_status