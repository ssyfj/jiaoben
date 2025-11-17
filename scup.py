# -*- coding: utf-8 -*-
"""
@author: liudie
@file: artCardAdd.py
@time: 2024/01/30 16:30
@desc: 用于艺术画框数据的添加
"""
import requests
import time
import json
from urllib.parse import urlparse, parse_qs

cmsgoUrl = "https://cmsgo.baidu-int.com"
cookie = 'UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; BDUSS=VRzTEtMRnYxRXVmOUp2WE14dE9MMDAwaFJ6ZHhtbVlQS3ZJVjQ0bFFSZ3l2Z3RuRVFBQUFBJCQAAAAAAAAAAAEAAAB4bwtcwejWvsvVw~oAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAADIx5GYyMeRma; jsdk-uuid=4b2323db-933e-4284-9a47-ae4592ea591e; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; HMACCOUNT=F16DA06AC285E10F; SECURE_UUAP_P_TOKEN=PT-1083703617826914305-d214gMsV9nDCs7MhSkOx-uuap; UUAP_P_TOKEN=PT-1083703617826914305-d214gMsV9nDCs7MhSkOx-uuap; UUAP_S_TOKEN=ST-1083704083944017921-rovX5PpfHQvfrzcAr0Zx-uuap; session=d8ea5ff2-ea0b-4afc-a729-97a5d54812ed; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1736752362; OSSID=1e769d13629f1524b0f93d5e18d99511; SECURE_ZT_EXTRA_INFO=YHsZYs9dq0CUnmFOWwoNituHQosXjh9EViSvXmi0TflWeR1JO7nBasPhaM9SdoUW1WCO8j5SLnahKhlZeBAg4imdLngyuSY2kw28_YAV_lI; ZT_EXTRA_INFO=YHsZYs9dq0CUnmFOWwoNituHQosXjh9EViSvXmi0TflWeR1JO7nBasPhaM9SdoUW1WCO8j5SLnahKhlZeBAg4imdLngyuSY2kw28_YAV_lI; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1088850100544925696-OGNjHhtzBSdkvGXT3BLD-beta; UUAP_P_TOKEN_OFFLINE=PT-1088850100544925696-OGNjHhtzBSdkvGXT3BLD-beta; bdWikiBusinessUserGuid=fbwE4BTqik; RT="z=1&dm=baidu-int.com&si=58dacfc4-d801-4ed7-a107-b7e84cf6ed34&ss=m6a6diss&sl=1&tt=78&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=7pv2j"; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1737700640'

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Cookie': cookie,
    'Origin': cmsgoUrl,
    'Pragma': 'no-cache',
    'Referer': f'{cmsgoUrl}/universe/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'X-Universe-Referer': f'{cmsgoUrl}/universe/#/cmsgoArt/artFormal',
    'client-id': '',
    'device-id': '',
    'sec-ch-ua': '"Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}

def getArtCards(filterTitle="《肯德基大金桶》"):
    """
        过滤需要的数据
    """
    screenArts = {}
    homecardArts = {}
    res = []
    
    # 打开并读取JSON文件
    with open('artScreen.json', 'r', encoding='utf-8') as file:
        screenDatas = json.load(file)
        for key, data in screenDatas["data_set"].items():
            if data["title"] == filterTitle:
                screenArts[key] = data
                
    with open('artHomecard.json', 'r', encoding='utf-8') as file:
        homecardDatas = json.load(file)
        for data in homecardDatas:
            if data["title"] == filterTitle:
                url = data["resource_url"]
                parsed_url = urlparse(url)
                query_params = parse_qs(parsed_url.query)
                key = query_params.get('art_id', [''])[0]
                if key == "":
                    continue
                homecardArts[key] = data

    for key, data in screenArts.items():
        if key in homecardArts:
            screenArts[key]["homecardInfo"] = homecardArts[key]

    return screenArts


def formatArtCards(artCard, categoryName="肯德基", categoryType="ADVERTISEMENT", startTime=1737820800, endTime=1737907200):
    """
        格式化平台需要的数据
    """
    dataFormat = {
        "real_id": artCard["id"],
        "title": artCard["title"],
        "desc": artCard["id"],
        "author": artCard["author"],
        "effect_time_period": [
            startTime,
            endTime
        ],
        "image": artCard["img"]["src"],
        "light_detail": None,
        "display_duration": 3600,
        "clock_template": {
            "name": "单行",
            "value": artCard["clockTemplate"]
        },
        "clock_coordinate_x": artCard["clockCoordinate"]["x"],
        "clock_coordinate_y": artCard["clockCoordinate"]["y"],

        "category_type": {
            "name": categoryName,
            "value": categoryType
        },
        
        "is_advertisement": False,  #默认值
        "hf_image": "",
        "is_visible_hf": {
            "name": "不展示",
            "value": 0
        }
    }

    if "videoUrl" in artCard.keys() and artCard["videoUrl"] != "":
        dataFormat["video"] = artCard["videoUrl"]

    if "homecardInfo" in artCard.keys():
        dataFormat["is_advertisement"] = artCard["homecardInfo"]["is_commercial"]
        dataFormat["hf_image"] = artCard["homecardInfo"]["bg_image"]
        dataFormat["is_visible_hf"] = {
            "name": "展示",
            "value": 1
        }

    return dataFormat

def updateArt(artCard):
    response = requests.post(
        f'{cmsgoUrl}/api/v1/screensaver/art/draft/add',
        headers=headers,
        json=artCard,
    )
    
    respJson = response.json()
    if respJson["success"] is True:
        print("------>更新成功",artCard["real_id"])
        return
    print("------>更新失败",artCard["real_id"])
    

if __name__ == '__main__':
    allArtCards = getArtCards()
    res = []
    for key, artCard in allArtCards.items():
        formatCard = formatArtCards(artCard)
        updateArt(formatCard)
