# -*- coding: utf-8 -*-
import requests
import openpyxl
from openpyxl import Workbook

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json;charset=UTF-8',
    'Cookie': 'UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; ssousername=liudie; jsdk-uuid=fe77de8a-488e-431a-946b-2e1c1d0f634f; crosssousername=liudie; Hm_lvt_822e11c38954ecab94ff3f058fe8c079=1704788354; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1716362879; OSSID=1e769d13629f1524b0f93d5e18d99511; session=29bba662-5661-4e34-b638-c78b9d9b80bd; AD_PLATFORM_ID=675af64738aeed88cf0d7068435328f1; SECURE_UUAP_P_TOKEN=PT-1008865010140528642-r2dp6yVacn-uuap; UUAP_P_TOKEN=PT-1008865010140528642-r2dp6yVacn-uuap; UUAP_S_TOKEN=ST-1009454511887933440-t5lZl-uuap; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1009487715945476097-XYMIBMiMQj-beta; UUAP_P_TOKEN_OFFLINE=PT-1009487715945476097-XYMIBMiMQj-beta; bdWikiBusinessUserGuid=fbwE4BTqik; TDS_SESSION=OTk1ZWIzMmEtZDcwMi00ZmY4LTg5YjAtM2JkMDFhNDRhNThj; crosgwusercred=YgOFGdHiaaUnSNHGXmclPtInbUo1sWGHIMHFC7O1rBa7nO9qW6csAy1MsvsIbIq3AlfVSvaI9NsgDuXl3yX9pA4b708bc0f137f08c6b5c7682c8ec2c06; casgwusercred=Ykxm7OcKxrUX0HR9Rlid8xVa1l1xDYPsdfQLuL0Bo6q1ewoTH9j/wOA3VEnpEjjueWHVAtNOS+u8fE1SmkNV9ADVosNQLLcX8qIx6om03YfLDYo02H1b7NO1Y7SC/5soLDZlA1+Ngy1EbLkMBLCQeKvtAUUZVOCK3FIxUzmzNrY=; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1718712061; RT="z=1&dm=baidu-int.com&si=a3364eda-27f1-4d0a-89cf-0b42ea34a572&ss=lxke7ljw&sl=1&tt=1f0&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=3mi&nu=8tbua4c3&cl=bfv"',
    'Origin': 'https://cmsgo.baidu-int.com',
    'Originalurl': 'https://cmsgo.baidu-int.com/static/screensaver/index.html#/screen_saver/universal_pool',
    'Pragma': 'no-cache',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'sec-ch-ua': '"Chromium";v="124", "Google Chrome";v="124", "Not-A.Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}
 
def getUserInfo():
    res = {}
    page = 1
    
    while True:
        params = {
            'page': page,
            'page_size': '200',
            'tab_type': '2',
        }

        response = requests.get(
            'https://cmsgo.baidu-int.com/api/v1/screensaver/card/search',
            params=params,
            headers=headers,
        )
        
        for item in response.json()["data"]["list"]:
            res[item["card_id"]] = {
                "publish_name": item["publish_name"],
                "check_name": item["check_user"],
                "pic": item
            }
        
        if page*200 >= response.json()["data"]['total_count']:
            break
        page += 1
        
    return res


def dealPicture(pic):
    if pic["source"] == "通用运营池":
        pic["pool_type"] = "GENERAL"
    else:
        pic["pool_type"] = "INDEPENDENT"
        
    pic["effective_model"] = pic["effective_model"]["value"]
    rids = []
    if pic["effective_ridlist"] == None:
        print(pic)
    for rid in pic["effective_ridlist"]:
        rids.append(rid["value"])
    pic["effective_ridlist"] = rids
    return pic

def getAllPictures(userInfo):
    response = requests.get("https://cmsgo.baidu-int.com/api/v1/screensaver/card_formal/infoscreendict")
    res = []
    pics = []
    suffix = "?x-bce-process=image/format,f_webp/quality,q_80"
    for pic in response.json()["data"]:
        response = requests.head(pic["background"]["src"])
        # try:
        file_size = int(response.headers.get('Content-Length', -1))/1000
        if file_size > 200:
            newUrl = pic["background"]["src"]+suffix
            newResponse = requests.head(newUrl)
            if newResponse.status_code != 200:
                print(newUrl)
                continue
            new_file_size = int(newResponse.headers.get('Content-Length', -1))/1000
            res.append([pic["title"],pic["background"]["src"],pic["background"]["src"]+suffix,"{}kb".format(file_size),"{}kb".format(new_file_size),userInfo[pic["id"]]["publish_name"],userInfo[pic["id"]]["check_name"]])
            newPic = dealPicture(userInfo[pic["id"]]["pic"])
            newPic["bg_image"] = newUrl
            pics.append(newPic)
        # except Exception as e:
        #     print(f"An error occurred: {e}")
    wb = Workbook()
    ws = wb.active
    for item in res:
        ws.append(item)
    wb.save("screensaver2.xlsx")
    print(pics)
    return pics
   
def addPic(pic):
    response = requests.post(
        'https://cmsgo.baidu-int.com/api/v1/screensaver/card_draft/add',
        headers=headers,
        json=pic,
    )
    print(response.text)

def diffPics(pics):
    res = {}
    page = 1
    
    while True:
        params = {
            'page': page,
            'page_size': '200',
            'tab_type': '1',
        }

        response = requests.get(
            'https://cmsgo.baidu-int.com/api/v1/screensaver/card/search',
            params=params,
            headers=headers,
        )
        
        for item in response.json()["data"]["list"]:
            res[item["card_id"]] = item
        
        if page*200 >= response.json()["data"]['total_count']:
            break
        page += 1
    
    prePics = []
    for pic in pics:
        cardId = pic["card_id"]
        pp = dealPicture(res[cardId])
        prePics.append(pp)

    return prePics

if __name__ == '__main__':
    users = getUserInfo()
    pics = getAllPictures(userInfo=users)
    for pic in pics:
        addPic(pic)
    prePics = diffPics(pics)
    print("------------pub--------------------")
    print(pics)
    print("------------pre--------------------")
    print(prePics)
    