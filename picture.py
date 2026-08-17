import json
import subprocess

def take_selfie():
    result = subprocess.run(['termux-camera-photo', '-c', '1', '/DCIM/termux/1.jpg'], stdout=subprocess.PIPE)
    selfie = json.loads(result.stdout.decode('utf-8'))
    return selfie.get('path', '1.jpg')

