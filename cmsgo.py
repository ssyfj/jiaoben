import requests
import math
import time
import hashlib

username = '3rd_musesmis_tob'
password = '6815022f83a225e8c'
timestamp = math.floor(time.time())
s = username + '-' + password + '-' + str(timestamp)
hash = hashlib.md5(s.encode()).hexdigest()
token = username + '-' + str(timestamp) + '-' + hash
headers = {
    'Content-Type': 'application/json',
    'Postman-Token': 'ef2adb18-b982-4746-a064-6149a413804e',
    'cache-control': 'no-cache',
    "Authorization": token
}

json_data = {
    'id': 0,
    'didp': '90',
    'desktopMode': 'STANDARD',
    'description': '测试秋月tob',
    'clientId': [
        'yRKnGD3m3B2qdbIW7RZGkkGXCO26Iicz',
    ],
    'groupId': '',
}

response = requests.post(
    'http://cmsgo-sandbox.baidu-int.com/muses-mis/launcher/client/third_party/publish',
    headers=headers,
    json=json_data,
)
print(response.text)