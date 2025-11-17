import requests

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Cookie': 'Hm_lvt_75bbe2af8eb8c61d6a1a637fa59da4a1=1723454692,1724660342; Hm_lpvt_75bbe2af8eb8c61d6a1a637fa59da4a1=1724660342; HMACCOUNT=F16DA06AC285E10F; SECURE_UUAP_P_TOKEN=PT-1028993615035965441-owvjtNfHbx-uuap; UUAP_P_TOKEN=PT-1028993615035965441-owvjtNfHbx-uuap; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; OSSID=1e769d13629f1524b0f93d5e18d99511; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1029775415521525760-xxvqZ3xJiQ-beta; UUAP_P_TOKEN_OFFLINE=PT-1029775415521525760-xxvqZ3xJiQ-beta; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; SECURE_ZT_USERNAME=bGl1ZGll; ZT_USERNAME=bGl1ZGll; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; UUAP_S_TOKEN=ST-1034863699521265665-AzH3aOnUG8PQg9D8hlVq-uuap; bdWikiBusinessUserGuid=fbwE4BTqik; JSESSIONID=F2BFBA596336C1731238047D4595C224; idc_permission_token=B948616439966DBE30F8F39694E7349C; RT="z=1&dm=baidu-int.com&si=a3364eda-27f1-4d0a-89cf-0b42ea34a572&ss=m0fecji0&sl=2&tt=17j&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=5w2"',
    'Pragma': 'no-cache',
    'Referer': 'https://xiaodu.baidu-int.com/didp-dumis/static-new/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Not/A)Brand";v="8", "Chromium";v="126", "Google Chrome";v="126"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}

cmsUrl = "cmsgo.baidu-int.com"
cmsHeaders = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Cookie': 'SECURE_UUAP_P_TOKEN=PT-1028993615035965441-owvjtNfHbx-uuap; UUAP_P_TOKEN=PT-1028993615035965441-owvjtNfHbx-uuap; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; OSSID=1e769d13629f1524b0f93d5e18d99511; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1029775415521525760-xxvqZ3xJiQ-beta; UUAP_P_TOKEN_OFFLINE=PT-1029775415521525760-xxvqZ3xJiQ-beta; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; SECURE_ZT_USERNAME=bGl1ZGll; ZT_USERNAME=bGl1ZGll; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; UUAP_S_TOKEN=ST-1034786362746273792-81KgDGD6lGybGeAobytk-uuap; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1723430081,1724742475; HMACCOUNT=F16DA06AC285E10F; bdWikiBusinessUserGuid=fbwE4BTqik; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1724944759; RT="z=1&dm=baidu-int.com&si=a3364eda-27f1-4d0a-89cf-0b42ea34a572&ss=m0ffkjav&sl=2&tt=31m&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=6wj"',
    'Pragma': 'no-cache',
    'Referer': 'https://'+cmsUrl+'/universe/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'X-Universe-Referer': 'https://'+cmsUrl+'/universe/#/cmsgo/client',
    'client-id': '',
    'device-id': '',
    'sec-ch-ua': '"Not/A)Brand";v="8", "Chromium";v="126", "Google Chrome";v="126"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}

def getAllPro():
    AllAppid = []
    page = 1
    while True:
        params = {
            'page': page,
            'pageSize': '100',
        }

        response = requests.get(
            'https://'+cmsUrl+'/api/v1/common/client/list',
            params=params,
            headers=cmsHeaders,
        ).json()
        
        for item in response["data"]:
            AllAppid.append(item["appid"])
        
        total = response["result_info"]["totalNum"]
        if page*100 >= total:
            break
        page += 1
    
    return AllAppid

def getProductInfo(appid):
    params = {
        'page': '1',
        'pageSize': '20',
        'filter': appid,
        'deviceType': '',
        'mine': 'true',
        'id': '',
    }
    device_type={"name":"Show","value":1}

    response = requests.get('https://xiaodu.baidu-int.com/didp-dumis/product/list', params=params, headers=headers).json()
    if response["code"] != 0:
        print("获取产品列表失败",response)
        return None
    Info = response["data"]["list"][0]
    if Info["deviceType"] == "mirror":
        device_type={
            "name": "Mirror",
            "value": 7
        }

    return Info["appName"],Info["appId"],Info["clientId"],device_type
    
def AddPro(appName,appId,clientId,device_type={"name":"Show","value":1}):
    json_data = {
        "name": appName,
        "product": appName,
        "device_type": device_type,
        "appid": appId,
        "clientid": clientId,
    }
    response = requests.post(
        'https://'+cmsUrl+'/api/v1/common/client/add',
        headers=cmsHeaders,
        json=json_data,
    )
    print(response.json())


if __name__ == '__main__':
    allAppids = getAllPro()
    with open('allPro.txt', 'r') as f:
        lines = f.readlines()
        for line in lines:
            if line.startswith("dm"):
                line = line.strip()
                if line not in allAppids:
                    info = getProductInfo(line)
                    if info is not None:
                        print(info)
                        AddPro(*info)
        
