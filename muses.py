# -*- coding: UTF-8 -*-
"""
@author: liudie
@file: intervene.py
@time: 2024/01/15 20:30
@desc: 用于云端设备初始化时，进行cmsgo屏保初始化
select id from cmsgo_rid where appid="dm5734804F5A87909F" and module="skill"
select id from cmsgo_rid where appid in ("dm119CFC9A457475E4") and module="skill"
select * from cmsgo_condition_formal where module="skill" and rids like "%||%
"""
import requests

appidsMap = {
    "newAppids":["dmF930D55D229B79C5"],
    "oldAppids": ["dm1954FB3A7F608D98"],
}
    
cmsgo_url = 'https://cmsgo.baidu-int.com/'
# cmsgo_url = 'https://cmsgo-sandbox.baidu-int.com/'
cmsgo_headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    # 'Cookie': 'UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; jsdk-uuid=abf901bf-e2f6-40fe-a47a-24620f81160d; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; OSSID=1e769d13629f1524b0f93d5e18d99511; SECURE_UUAP_P_TOKEN=PT-1185541775553400833-URq4eC2xFrDb8lLqU9Pt-uuap; UUAP_P_TOKEN=PT-1185541775553400833-8cf2cff8e9066b2922df1c6ba5ce233cbb31f440d08a53eae45c6d56fa0272ea-uuapenc; bdWikiBusinessUserGuid=fbwE4BTqik; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1193200138223513601-vwAOH1EA6zEhYZz9gg9c-beta; UUAP_P_TOKEN_OFFLINE=PT-1193200138223513601-20b0e9a670246028cf7f531ef9192d268f23e8adc6170fa388849ce7d4c2180d-betaenc; UUAP_S_TOKEN=ST-1193200138269650944-ptd97m0IyYLMJDoDHnn6-beta; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1762410782; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1762410782; HMACCOUNT=CB636A5BC65CB334; RT="z=1&dm=baidu-int.com&si=01a54ae0-85e0-4ae7-bd30-6939bc7713c2&ss=mhn2tdkb&sl=1k&tt=1if&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=2q415&ul=2q4aq&hd=2q4gh"',
    'Cookie': 'UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; jsdk-uuid=abf901bf-e2f6-40fe-a47a-24620f81160d; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; HMACCOUNT=CB636A5BC65CB334; OSSID=1e769d13629f1524b0f93d5e18d99511; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1760583981; SECURE_UUAP_P_TOKEN=PT-1185541775553400833-URq4eC2xFrDb8lLqU9Pt-uuap; UUAP_P_TOKEN=PT-1185541775553400833-8cf2cff8e9066b2922df1c6ba5ce233cbb31f440d08a53eae45c6d56fa0272ea-uuapenc; UUAP_S_TOKEN=ST-1187079596005093377-w5GJeF2PIn0gmij9ExZf-uuap; bdWikiBusinessUserGuid=fbwE4BTqik; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1193200138223513601-vwAOH1EA6zEhYZz9gg9c-beta; UUAP_P_TOKEN_OFFLINE=PT-1193200138223513601-20b0e9a670246028cf7f531ef9192d268f23e8adc6170fa388849ce7d4c2180d-betaenc; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1762410956; RT="z=1&dm=baidu-int.com&si=01a54ae0-85e0-4ae7-bd30-6939bc7713c2&ss=mhn4s87w&sl=1&tt=3a&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf"',
    'Origin': cmsgo_url,
    'Pragma': 'no-cache',
    'Referer': cmsgo_url,
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'X-Universe-Referer': cmsgo_url,
    'client-id': '',
    'device-id': '',
    'sec-ch-ua': '"Not/A)Brand";v="8", "Chromium";v="126", "Google Chrome";v="126"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}

didp_headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json;charset=UTF-8',
    'Cookie': 'HMACCOUNT=CB636A5BC65CB334; Hm_lvt_75bbe2af8eb8c61d6a1a637fa59da4a1=1760583822; Hm_lpvt_75bbe2af8eb8c61d6a1a637fa59da4a1=1761796369; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; jsdk-uuid=abf901bf-e2f6-40fe-a47a-24620f81160d; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; OSSID=1e769d13629f1524b0f93d5e18d99511; SECURE_UUAP_P_TOKEN=PT-1185541775553400833-URq4eC2xFrDb8lLqU9Pt-uuap; UUAP_P_TOKEN=PT-1185541775553400833-8cf2cff8e9066b2922df1c6ba5ce233cbb31f440d08a53eae45c6d56fa0272ea-uuapenc; UUAP_S_TOKEN=ST-1185591817094066177-OJH8s5AsgZ3ODnDAGb8W-uuap; JSESSIONID=CA099C95B4417ED4B692BD71F31E3EBD; idc_permission_token=0F49CC8DFADDBC2629A9A5EF73960165; bdWikiBusinessUserGuid=fbwE4BTqik; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1193200138223513601-vwAOH1EA6zEhYZz9gg9c-beta; UUAP_P_TOKEN_OFFLINE=PT-1193200138223513601-20b0e9a670246028cf7f531ef9192d268f23e8adc6170fa388849ce7d4c2180d-betaenc; RT="z=1&dm=baidu-int.com&si=01a54ae0-85e0-4ae7-bd30-6939bc7713c2&ss=mhn2tdkb&sl=1n&tt=1ff&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=2slkr&nu=z7920n&cl=2r1p5"',
    'Origin': 'https://xiaodu.baidu-int.com',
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

def getProductInfo(appid):
    params = {
        'page': '1',
        'pageSize': '200',
        'filter': appid,
        'deviceType': '',
        'mine': 'true'
    }

    response = requests.get('https://xiaodu.baidu-int.com/didp-dumis/product/list', params=params,  headers=didp_headers)
    # print(response.json())
    return response.json()["data"]["list"][0]


def AddDeviceInfo(appId):
    appInfo = getProductInfo(appId)
    json_data = {
        'name': appInfo["appName"],
        'product': appInfo["appName"],
        'device_type': {
            'name': 'Show',
            'value': 1,
        },
        'appid': appId,
        'clientid': appInfo["clientId"],
    }

    response = requests.post(
        cmsgo_url + 'api/v1/common/client/add',
        headers = cmsgo_headers,
        json=json_data,
    )

    print(response)

def getDeskMode(appid):
    appInfo = getProductInfo(appid)
    params = {
        'page': '1',
        'page_size': '200',
        'clientid': appInfo["clientId"],
    }

    response = requests.get(
        cmsgo_url + 'muses-mis/launcher/client/listConf',
        params=params,
        headers=cmsgo_headers,
    )

    modes = []
    for item in response.json()["data"]["list"]:
        if item["desktopMode"] not in modes:
            modes.append(item["desktopMode"])
            
    return appInfo["clientId"], modes
    
def AddMusesDevice(clientId,clientName,mode):
    json_data = {
        'didp': '*',
        'desktopMode': mode,
        'description': '{}设备{}模式初始化版本'.format(clientName,mode),
        'clientId': [
            clientId,
        ],
    }

    #添加设备到草稿表
    response = requests.post(
        cmsgo_url + 'muses-mis/launcher/client/draft/add',
        headers=cmsgo_headers,
        json=json_data,
    )

def submitAndcheck(clientIds):
    params = {
        'page': '1',
        'page_size': '200',
    }

    ids = []

    response = requests.get(
        cmsgo_url + 'muses-mis/launcher/client/draft/list',
        params=params,
        headers=cmsgo_headers,
    )

    for item in response.json()["data"]["list"]:
        if item["clientId"] in clientIds and item["check_status"]["prop"] == 0:
            ids.append(item["id"])

    for id in ids:
        json_data = {
            'id': id,
            'check_status': {
                'name': '审核通过',
                'prop': 2,
            },
            'check_comment': '',
        }

        response = requests.post(
            cmsgo_url + 'muses-mis/launcher/client/draft/submit',
            headers=cmsgo_headers,
            json=json_data,
        )

        response = requests.post(
            cmsgo_url + 'muses-mis/launcher/client/draft/check',
            headers=cmsgo_headers,
            json=json_data,
        )


def getConfId(clientIds):
    params = {
        'page': '1',
        'page_size': '200',
    }

    response = requests.get(
        cmsgo_url + 'muses-mis/launcher/client/listConf',
        params=params,
        headers=cmsgo_headers,
    )

    res = {}
    for item in response.json()["data"]["list"]:
        if item["clientId"] in clientIds:
            if item["clientId"] not in res:
                res[item["clientId"]] = {}
            res[item["clientId"]][item["desktopMode"]] = item["id"]

    return res

def getGroupByClientMode(clientId, mode):
    params = {
        'page': '1',
        'page_size': '200',
        'clientid': clientId,
        'desktopMode': mode,
    }

    response = requests.get(
        cmsgo_url + 'muses-mis/launcher/group/listGroup',
        params=params,
        headers=cmsgo_headers,
    )
    group = None
    #开始查找合适的
    # print(response.json()["data"]["list"])
    # exit(0)
    for item in response.json()["data"]["list"]:
        if item["groupid"] != "":
            continue
        confInfo = item["confName"].split(",")[0]
        if confInfo == "SP*" or confInfo.startswith("SP>="):
            if confInfo != "SP*" and confInfo.split(">=")[1].isdigit() is False:
                continue
            
            if group is None:
                group = item
                
            if confInfo == "SP*":
                continue
            if group["confName"].split(",")[0] == "SP*":
                group = item
            else:
                if int(confInfo.split(">=")[1]) > int(group["confName"].split(",")[0].split(">=")[1]):
                    group = item
    
    return group

def AddGroupDraft(confId,confName, group):
    del group["confId"]
    if group["shortcuts"] == "" or group["shortcuts"] is None:
        group["shortcuts"] = []
    if group["paginationShortcuts"] == "" or group["paginationShortcuts"] is None:
        group["paginationShortcuts"] = []
    
    group["description"] = "{}设备{}模式默认初始化频道组合与{}的{}打平".format(confName,mode,group["confName"],group["name"])
    group["name"] = "{}设备{}模式默认初始化频道组合".format(confName,mode)
    group["confIds"] = [confId]
    # print(group)
    # if group["desktopMode"] != "STUDY_MODE":
    #     return
    response = requests.post(
        cmsgo_url + 'muses-mis/launcher/group/draft/add',
        headers=cmsgo_headers,
        json=group,
    )
    print(response.json())


def groupSubmitAndcheck(clientIds):
    params = {
        'page': '1',
        'page_size': '200',
    }

    ids = []

    response = requests.get(
        cmsgo_url + 'muses-mis/launcher/group/draft/list',
        params=params,
        headers=cmsgo_headers,
    )

    for item in response.json()["data"]["list"]:
        if item["clientid"] in clientIds and item["check_status"]["prop"] == 0:
            ids.append(item["id"])

    for id in ids:
        json_data = {
            'id': id,
            'check_status': {
                'name': '审核通过',
                'prop': 2,
            },
            'check_comment': '',
        }

        response = requests.post(
            cmsgo_url + 'muses-mis/launcher/group/draft/submit',
            headers=cmsgo_headers,
            json=json_data,
        )

        response = requests.post(
            cmsgo_url + 'muses-mis/launcher/group/draft/check',
            headers=cmsgo_headers,
            json=json_data,
        )


if __name__ == "__main__": 
    #1.添加到设备端
    # for appid in appidsMap["newAppids"]:
    #     AddDeviceInfo(appid)

    oldClientIds, clientIds, modesList,clientNames = [], [], [], []
    for idx in range(len(appidsMap["oldAppids"])):
        oldCli, modes = getDeskMode(appidsMap["oldAppids"][idx])
        appInfo = getProductInfo(appidsMap["newAppids"][idx])
        modesList.append(modes)
        oldClientIds.append(oldCli)
        clientIds.append(appInfo["clientId"])
        clientNames.append(appInfo["appName"])
        # 2.添加到muses的生效设备草稿表
        for mode in modes:
            AddMusesDevice(appInfo["clientId"],appInfo["appName"],mode)

    # 3.审核添加到生效设备正式表
    submitAndcheck(clientIds)

    # #4.获取正式表的ID
    confIdInfo = getConfId(clientIds)
    
    # # 5.获取最匹配的频道组合
    for idx in range(len(oldClientIds)):
        for mode in modesList[idx]:
            group = getGroupByClientMode(oldClientIds[idx], mode)
            if group is not None:
                AddGroupDraft(confIdInfo[clientIds[idx]][mode], clientNames[idx],group)
    
    # 6.提交审核
    groupSubmitAndcheck(clientIds)
