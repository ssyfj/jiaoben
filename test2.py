# -*- coding: utf-8 -*-
import requests
import os

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Origin': 'https://cmsgo.baidu-int.com',
    'Pragma': 'no-cache',
    'Referer': 'https://cmsgo.baidu-int.com/universe/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'X-Universe-Referer': 'https://cmsgo.baidu-int.com/universe/#/cmsgoArt/artFormal',
    'client-id': '',
    'device-id': '',
    'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'Cookie': 'UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; SECURE_UUAP_P_TOKEN=PT-1160230003656323072-eTFXwje8pMXaUp35MUqP-uuap; UUAP_P_TOKEN=PT-1160230003656323072-f162f8b51a676674b797b0624c149929b2e7b824a445d90b19b3b9fe6ec609b1-uuapenc; jsdk-uuid=abf901bf-e2f6-40fe-a47a-24620f81160d; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; UUAP_S_TOKEN=ST-1160240835316432896-SZqcXDOG6dwHVRrna7zn-uuap; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1754552576; HMACCOUNT=CB636A5BC65CB334; OSSID=1e769d13629f1524b0f93d5e18d99511; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1164208942955864064-Oh7mKTYScXo7m2rWfYrD-beta; UUAP_P_TOKEN_OFFLINE=PT-1164208942955864064-299d6dcede3d5b91ed98ad75593e65c4ebe1ed1b6ad50a839a0e9bc44df1f65d-betaenc; SECURE_ZT_EXTRA_INFO=ygPNiB-DH6btHF8kwJPVdl6sqjFskBc0POGmaMWc9U3dl9tftWTByndTTsUu0n8_gs7KsNSnrUyEK7lpuguBr6W-FHUsRvOd3pJAyihsGCw; ZT_EXTRA_INFO=ygPNiB-DH6btHF8kwJPVdl6sqjFskBc0POGmaMWc9U3dl9tftWTByndTTsUu0n8_gs7KsNSnrUyEK7lpuguBr6W-FHUsRvOd3pJAyihsGCw; session=e511d902-e2cc-4430-8b96-80678e8871be; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1756091100; RT="z=1&dm=baidu-int.com&si=2e364b24-2e3e-4021-8078-dae7922c42cb&ss=meqiwde5&sl=a&tt=2vn&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=ehg7"',
}

ltemp_json_data = {
    'real_id': 'l-yunxiangkan-6',
    'title': '《小猪佩奇第十季》',
    'desc': 'l-yunxiangkan-6',
    'author': '云享看',
    'effect_time_period': None,
    'is_advertisement': True,
    'image': 'https://dustatic.bdstatic.com/sync/cms_go/20250801/f957ccdbfe1a4bea9708fe7aa1335387.webp',
    'video': '',
    'hf_image': 'https://dustatic.bdstatic.com/sync/cms_go/20250801/f957ccdbfe1a4bea9708fe7aa1335387.webp',
    'category_type': {
        'name': '云享看',
        'value': 'YUNXIANGKAN',
    },
    'light_detail': None,
    'display_duration': 3600,
    'clock_template': {
        'name': '单行',
        'value': 'ONE_LINE_TIME',
    },
    'clock_coordinate_x': 65,
    'clock_coordinate_y': 65,
    'is_visible_hf': {
        'name': '展示',
        'value': 1,
    },
}

ptemp_json_data = {
    "real_id": "p-yunxiangkan-6",
    "title": "《小猪佩奇第十季》",
    "desc": "p-yunxiangkan-6",
    "author": "云享看",
    "effect_time_period": None,
    "is_advertisement": True,
    "image": "https://dustatic.bdstatic.com/sync/cms_go/20250801/feaa39c73ea94f23b5c21792aecccd24.webp",
    "video": "",
    "hf_image": "https://dustatic.bdstatic.com/sync/cms_go/20250801/f957ccdbfe1a4bea9708fe7aa1335387.webp",
    "category_type": {
        "name": "云享看",
        "value": "YUNXIANGKAN"
    },
    "light_detail": None,
    "display_duration": 3600,
    "clock_template": {
        "name": "单行",
        "value": "ONE_LINE_TIME"
    },
    "clock_coordinate_x": 246,
    "clock_coordinate_y": 80,
    "is_visible_hf": {
        "name": "展示",
        "value": 1
    }
}

endIndex = 6

artMap = {
    "流浪地球2": {
        "l-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/dd2e660e942e408992dbd417755d94b5.webp",
        "p-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/50331eaac5da4cebaa8116f6b9c3f4ea.webp"
    },
    "小猪佩奇第十一季": {
        "l-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/ca83d13fefad41428714e45597122cdb.webp",
        "p-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/391066373809451092febef8c203b678.webp"
    },
    "我的世界大电影": {
        "l-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/fb513000cb6a46b785e19c32d2bc476b.webp",
        "p-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/e7ff6579a7aa49afb2c370405b749571.webp"
    },
    "穿越极致美洲": {
        "l-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/0a31e83a2eba44988f7bab2a6315a79d.webp",
        "p-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/9591b3b8e87b4ddc814172504573af83.webp"
    },
    "疯狂动物城": {
        "l-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/e181b877413b45c48c18f4dc7b18821f.webp",
        "p-path": "https://dustatic.bdstatic.com/sync/cms_go/20250825/39e0983ed9e741bb95278170f6ff4b7e.webp"
    }
}

def addArt(title,artItem,index):
    ltemp_json_data["title"] = f"《{title}》"
    ltemp_json_data["real_id"] = f"l-yunxiangkan-{index}"
    ltemp_json_data["desc"] = f"l-yunxiangkan-{index}"
    ltemp_json_data["image"] = artItem["l-path"]
    ltemp_json_data["hf_image"] = artItem["l-path"]

    print(ltemp_json_data)

    ptemp_json_data["title"] = f"《{title}》"
    ptemp_json_data["real_id"] = f"p-yunxiangkan-{index}"
    ptemp_json_data["desc"] = f"p-yunxiangkan-{index}"
    ptemp_json_data["image"] = artItem["p-path"]
    ptemp_json_data["hf_image"] = artItem["l-path"]

    print(ptemp_json_data)


    response = requests.post(
        'https://cmsgo.baidu-int.com/api/v1/screensaver/art/draft/add',
        headers=headers,
        json=ltemp_json_data,
    )


    response = requests.post(
        'https://cmsgo.baidu-int.com/api/v1/screensaver/art/draft/add',
        headers=headers,
        json=ptemp_json_data,
    )



if __name__ == '__main__':
    start = endIndex
    for title,item in artMap.items():
        start += 1
        addArt(title,item,start)