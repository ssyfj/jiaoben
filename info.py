import requests
# info.py

def getUserId(sn):
    cookies = {
        'Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733': '1701931332',
        'Hm_lvt_4ffef2c21cca37a97aeb139e5259f733': '1701931307',
        'OSSID': '1e769d13629f1524b0f93d5e18d99511',
        'PHPSESSID': 'ST-939531351688953856-y1YKz-uuap',
        'SECURE_UUAP_P_TOKEN_OFFLINE': 'PT-936211126970802176-Pz4qLimfEy-beta',
        'UUAP_P_TOKEN_OFFLINE': 'PT-936211126970802176-Pz4qLimfEy-beta',
        'UUAP_TRACE_TOKEN_OFFLINE': '1539210f5aa03fe6f0a9b1847c1181de',
    }

    headers = {
        'Content-Type': 'multipart/form-data; boundary=----WebKitFormBoundaryrqonHNfAqnahaXE8',
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'zh-CN,zh-Hans;q=0.9',
        'Host': 'dumioss.baidu-int.com',
        'Origin': 'https://dumioss.baidu-int.com',
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.1 Safari/605.1.15',
        'Connection': 'keep-alive',
        'Referer': 'https://dumioss.baidu-int.com/',
        'Originalurl': 'https://dumioss.baidu-int.com/#/others/deviceinfo',
    }

    data = '------WebKitFormBoundaryrqonHNfAqnahaXE8\r\nContent-Disposition: form-data; name="sn"\r\n\r\n'+sn+'\r\n------WebKitFormBoundaryrqonHNfAqnahaXE8\r\nContent-Disposition: form-data; name="phone"\r\n\r\n\r\n------WebKitFormBoundaryrqonHNfAqnahaXE8\r\nContent-Disposition: form-data; name="dumi_id"\r\n\r\n\r\n------WebKitFormBoundaryrqonHNfAqnahaXE8\r\nContent-Disposition: form-data; name="is_hotel"\r\n\r\n\r\n------WebKitFormBoundaryrqonHNfAqnahaXE8\r\nContent-Disposition: form-data; name="circle_number"\r\n\r\n\r\n------WebKitFormBoundaryrqonHNfAqnahaXE8--\r\n'

    response = requests.post('https://dumioss.baidu-int.com/oss/get_device_info', cookies=cookies, headers=headers, data=data)
    resp = response.json()
    uid = ""
    try:
        uid = resp['data']['list'][0]['dumid']
    except IndexError:
        pass
    return uid
    
    
def main():
    cuidInfo = {}
    with open("t1.txt", "r") as fp:
        for line in fp:
            cinfo = line.strip().split("	")
            cuidInfo[cinfo[0]] = cinfo

    with open("t2.txt", "w") as fp:
        for sn in cuidInfo:
            uid = getUserId(sn)
            if uid == "":
                print(sn+"\n")
            cuidInfo[sn].append(uid)
            fp.write(",".join(cuidInfo[sn])+"\n")
    
def adj():
    cuidInfo = []
    with open("t2.txt", "r") as fp:
        for line in fp:
            cinfo = line.strip().split(",")
            cuidInfo.append([cinfo[2],cinfo[0],cinfo[1]])
    
    with open("t3.txt", "w") as fp:
        for cinfo in cuidInfo:
            fp.write(",".join(cinfo)+"\n")

if __name__ == "__main__":
    adj()