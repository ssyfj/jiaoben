import os
import json
import requests

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Originalurl': 'https://cmsgo.baidu-int.com/static/muses-mis/index.html#/tv/merge_channel_formal',
    'Pragma': 'no-cache',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'sec-ch-ua': '"Chromium";v="136", "Google Chrome";v="136", "Not.A/Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'Cookie': 'HMACCOUNT=F16DA06AC285E10F; SECURE_UUAP_P_TOKEN=PT-1130233588915900416-2pfKtL4yTVHYXDIUe95p-uuap; UUAP_P_TOKEN=PT-1130233588915900416-2pfKtL4yTVHYXDIUe95p-uuap; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; SECURE_ZT_EXTRA_INFO=ygPNiB-DH6btHF8kwJPVdl6sqjFskBc0POGmaMWc9U3dl9tftWTByndTTsUu0n8_gs7KsNSnrUyEK7lpuguBr6W-FHUsRvOd3pJAyihsGCw; ZT_EXTRA_INFO=ygPNiB-DH6btHF8kwJPVdl6sqjFskBc0POGmaMWc9U3dl9tftWTByndTTsUu0n8_gs7KsNSnrUyEK7lpuguBr6W-FHUsRvOd3pJAyihsGCw; UUAP_S_TOKEN=ST-1130461082256306176-CbEHKKZyFoorynUSJDtj-uuap; OSSID=1e769d13629f1524b0f93d5e18d99511; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1132047221515485185-F9a2HtqDL2J5O1YbTW0z-beta; UUAP_P_TOKEN_OFFLINE=PT-1132047221515485185-72f1ac2b478e4d980aa57d5e8b30839151d26e99371fe2f659b54aad3c4ce503-betaenc; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1746771146; bdWikiBusinessUserGuid=fbwE4BTqik; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1748247257; RT="z=1&dm=baidu-int.com&si=0809f263-2e93-4c9b-91ad-28e4961397fe&ss=mb503go7&sl=q&tt=j03&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=ujla"',
}

def getAllAppids():
    appids = []
    clientIds = []
    with open('widget.txt', 'r', encoding='utf-8') as file:
        lines = file.readlines()
        for line in lines:
            appids.append(line.strip().split("\t")[1])
    
    appids = set(appids)
    with open('product.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
        for item in data['product_list']:
            if item["appid"] in appids:
                clientIds.append(item['clientId'])
        
    return clientIds

def JudgeGroup(clientId):
    params = {
        'page': '1',
        'page_size': '200',
        'id': '',
        'name': '',
        'ch_name': '',
        'conf_name': '',
        'desc': '',
        'clientid': clientId,
        'desktopMode': '',
        'check_status': '',
    }

    response = requests.get(
        'https://cmsgo.baidu-int.com/muses-mis/launcher/group/listGroup',
        params=params,
        headers=headers,
    )
    respJson = response.json()
    if response.status_code != 200 or respJson['code'] != 0:
        raise Exception("请求失败")
    
    # 遍历所有的找到有81推荐的频道
    filterGroup = []
    for group in respJson['data']['list']:
        if 81 in group["channels"]:
            filterGroup.append(group)
    
    return filterGroup

def getClientInfo(clientIds):
    info = []
    with open('product.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
        for item in data['product_list']:
            if item["clientId"] in clientIds:
                info.append({
                    "clientId": item["clientId"],
                    "name": item["clientName"],
                })
                
    return info

def judgeDidpVersion(clientid):
    # 判断基线大于60的版本
    pass
    
def updateGroup(group):
    # print(group)
    if group["shortcuts"] is None:
        group["shortcuts"] = []
    group["confIds"] = [group["confId"]]
    
    if group["homeId"] == 81:
        group["homeId"] = 1525
    
    tmplist = []
    for ch in group["channels"]:
        if isinstance(ch, int) and ch == 81:
            tmplist.append(1525)
        else:
            tmplist.append(ch)
            
    group["channels"] = tmplist
    
    response = requests.post(
        'https://cmsgo.baidu-int.com/muses-mis/launcher/group/saveGroup',
        headers=headers,
        json=group,
    )
    respJson = response.json()
    if response.status_code != 200 or respJson['code'] != 0:
        raise Exception("请求失败")
    else:
        print(f"更新成功: {group['name']}")

def submit(id):
    json_data = {
        'id': id,
    }

    response = requests.post(
        'https://cmsgo.baidu-int.com/muses-mis/launcher/group/draft/submit',
        headers=headers,
        json=json_data,
    )


def check(id):
    json_data = {
        'id': id,
        'check_status': {
            'name': '审核通过',
            'prop': 2,
        },
        'check_comment': '',
    }

    response = requests.post(
        'https://cmsgo.baidu-int.com/muses-mis/launcher/group/draft/check',
        headers=headers,
        json=json_data,
    )

if __name__ == "__main__":
    # clientids = getAllAppids()
    # filterClientids = []
    # filterGroupMap = {}
    # for clientid in clientids:
    #     filterGroup = JudgeGroup(clientid)
    #     if len(filterGroup) > 0:
    #         print(f"{clientid} 有81推荐的频道分组")
    #         filterClientids.append(clientid)
    #         filterGroupMap[clientid] = filterGroup
            
    # infos = getClientInfo(filterClientids)
    # print(infos)
    
    # filterInfos = []
    # for info in infos:
    #     if "公开" in info["name"]:
    #         filterInfos.append(info)
    
    # for info in filterInfos:
    #     for gp in filterGroupMap[info["clientId"]]:
    #         updateGroup(gp)
    
    
    for id in  range(1142,1147):
        submit(id)
        check(id)
    
    
    
            # exit(0)
    # print(infos)
    # print(len(filterClientids))
    # print(filterClientids)