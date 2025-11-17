# -*- coding: utf-8 -*-
import json,csv,os
import requests
from urllib.parse import unquote

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Cookie': 'UUAP_TRACE_TOKEN_OFFLINE=0e313a015aab528193c2d48b731e8ed1; UUAP_TRACE_TOKEN=0e313a015aab528193c2d48b731e8ed1; ssousername=wanjingmiao; projectCid=90445568-21aa-4e76-acab-faa4f4801ed5; jsdk-user=/Og5yqwhATqZ+D1+9o2r/Q==; HMACCOUNT=7D09BFC5E96E6143; TDS_SESSION=M2FlNGQxMWQtMTE3Ny00MjVhLWE3YzEtNjI3NmYzNjQxNTY2; SECURE_UUAP_P_TOKEN=PT-1018097413934403585-fTL5VSPkck-uuap; UUAP_P_TOKEN=PT-1018097413934403585-fTL5VSPkck-uuap; UUAP_S_TOKEN=ST-1018102178118455297-hsG5L-uuap; OSSID=e07810a428148cda47ea4037154e1a74; jsdk-uuid=3e828663-9074-4a65-a78c-8d5060884c95; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1027902144173748224-VQJ7mYiQNw-beta; UUAP_P_TOKEN_OFFLINE=PT-1027902144173748224-VQJ7mYiQNw-beta; bdWikiBusinessUserGuid=iMVrdHnLh7; RT="z=1&dm=baidu-int.com&si=a5dbdcf7-f8fe-4f4f-a106-58f566cdcf51&ss=lzmcceoz&sl=0&tt=0&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=xl&ul=162wv&hd=162x2"; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1723189602; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1723196337',
    # 'Cookie': 'UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1022137067688333313-fz75sfOSa2-beta; UUAP_P_TOKEN_OFFLINE=PT-1022137067688333313-fz75sfOSa2-beta; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; HMACCOUNT=F16DA06AC285E10F; OSSID=1e769d13629f1524b0f93d5e18d99511; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1721639309; SECURE_UUAP_P_TOKEN=PT-1025125275825057793-rALwbGA1zk-uuap; UUAP_P_TOKEN=PT-1025125275825057793-rALwbGA1zk-uuap; UUAP_S_TOKEN=ST-1025847350340820992-2mDC4-uuap; jsdk-uuid=66f34610-a445-4c56-bcf3-9cdac502c659; bdWikiBusinessUserGuid=fbwE4BTqik; SECURE_ZT_USERNAME=bGl1ZGll; ZT_USERNAME=bGl1ZGll; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1723195175; RT="z=1&dm=baidu-int.com&si=a3364eda-27f1-4d0a-89cf-0b42ea34a572&ss=lzmhrz6c&sl=3&tt=1n3&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=utmq"',
    'Pragma': 'no-cache',
    'Referer': 'https://cmsgo.baidu-int.com/universe/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'X-Universe-Referer': 'https://cmsgo.baidu-int.com/universe/#/cmsgoArt/galleryFormal',
    'client-id': '',
    'device-id': '',
    'sec-ch-ua': '"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}


def getFileInfo():
    nameMap = {
        "收割机" : "收割",
        "尖叫" : "呐喊",
        "神速" : "安全祈愿"
    }

    nameResMap = {
        "尖叫" : "《呐喊》",
        "神速" : "《安全祈愿》"
    }

    res = {
        "l": [],
        "p": []
    }
    resMap = {}

    originData = {}
    with open('art.json') as f:
        artData = json.load(f)
        originData["l"] = artData["landscape_arts"]
        originData["p"] = artData["portrait_arts"]

    targetData = {}
    with open("ai-p.csv"  ,'r', encoding='utf-8', errors='ignore') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            posInfo = row[0].split('/')
            if posInfo[4] not in targetData :
                targetData[posInfo[4]] = {}
            decoded_url = unquote(row[2])
            filename = os.path.basename(decoded_url)
            if filename not in targetData[posInfo[4]]:
                targetData[posInfo[4]][filename] = decoded_url

    for dir in ["l","p"]:
        for item in originData[dir]:
            del item["id"]
            del item["is_deleted"]
            item["desc"] = "4K-"+item["desc"]
            title = item["title"].split("》")[0][1:]
            newName = item["title"]
            if item["author"] == "" :
                item["author"] = "未知"
                
            if title in nameResMap.keys():
                newName = nameResMap[title]
            
            if title in nameMap.keys():
                title = nameMap[title]
            
            change = False
            for fn in targetData[dir]:
                if title in fn:
                    if not targetData[dir][fn].endswith("mp4"):
                        item["image"] = targetData[dir][fn]
                    else:
                        item["video"] = targetData[dir][fn]
                    item["title"] = newName
                    if item["name"] not in resMap.keys():
                        res[dir].append(item)
                        resMap[item["name"]] = item
                    change = True
                    
            if not change:
                print(item['title'],item["real_id"])
    return res

def addDraft(fileInfo):
    response = requests.post(
        'https://cmsgo.baidu-int.com/api/v1/screensaver/art/draft/add',
        headers=headers,
        json=fileInfo,
    )
    print(response.text)

def submit():
    params = {
        'page': '1',
        'pageSize': '200',
        'action': 'list',
    }

    response = requests.get(
        'https://cmsgo.baidu-int.com/api/v1/screensaver/art/draft/list',
        params=params,
        headers=headers,
    )
    print(response.json())
    for item in response.json()["data"]:
        json_data = {
            'id': item["id"],
        }

        response = requests.post(
            'https://cmsgo.baidu-int.com/api/v1/screensaver/art/draft/submit',
            headers=headers,
            json=json_data,
        )
        print(response)
        
def check():
    params = {
        'page': '1',
        'pageSize': '200',
        'action': 'list',
    }

    response = requests.get(
        'https://cmsgo.baidu-int.com/api/v1/screensaver/art/draft/list',
        params=params,
        headers=headers,
    )
    
    for item in response.json()["data"]:
        json_data = {
            'id': item["id"],
            'check_comment': '',
            'check_status': {
                'name': '审核通过',
                'value': 2,
            },
        }

        response = requests.post(
            'https://cmsgo.baidu-int.com/api/v1/screensaver/art/draft/check',
            headers=headers,
            json=json_data,
        )
        print(response.text)
        
def getAllArts():
    res = []
    page = 1
    while True:
        params = {
            'page': str(page),
            'pageSize': '200',
            'action': 'list',
        }

        response = requests.get(
            'https://cmsgo.baidu-int.com/api/v1/screensaver/art/formal/list',
            params=params,
            headers=headers,
        )
        
        res.extend(response.json()["data"])
        
        if response.json()["result_info"]["totalNum"] <= 200*page:
            break
        page += 1
    print(len(res))
    return res

def addGroup():
    reqData = None
    with open('art.json') as f:
        reqData = json.load(f)
    
    # 获取所有资源
    resourceMap = {}
    arts = getAllArts()
    for art in arts:
        resourceMap[art["desc"]] = art

    # 修正资源
    for dir in ["landscape_arts","portrait_arts"]:
        for i in range(len(reqData[dir])):
            desc = "4K-" + reqData[dir][i]["desc"]
            if desc in resourceMap.keys():
                reqData[dir][i] = resourceMap[desc]

    response = requests.post(
        'https://cmsgo.baidu-int.com/api/v1/screensaver/art_gallery/draft/add',
        headers=headers,
        json=reqData,
    )
    print(response)


if __name__ == '__main__':
    # res = getFileInfo()
    # for dir in ['l','p']:
    #     for item in res[dir]:
    #         addDraft(item)
    # submit()
    check()
    # addGroup()
