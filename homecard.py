# -*- coding: utf-8 -*-
import requests
import csv,os
 
        
headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Cookie': 'UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; ssousername=liudie; jsdk-uuid=fe77de8a-488e-431a-946b-2e1c1d0f634f; crosssousername=liudie; Hm_lvt_822e11c38954ecab94ff3f058fe8c079=1704788354; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1716362879; OSSID=1e769d13629f1524b0f93d5e18d99511; session=29bba662-5661-4e34-b638-c78b9d9b80bd; AD_PLATFORM_ID=675af64738aeed88cf0d7068435328f1; SECURE_UUAP_P_TOKEN=PT-1008865010140528642-r2dp6yVacn-uuap; UUAP_P_TOKEN=PT-1008865010140528642-r2dp6yVacn-uuap; UUAP_S_TOKEN=ST-1009454511887933440-t5lZl-uuap; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1009487715945476097-XYMIBMiMQj-beta; UUAP_P_TOKEN_OFFLINE=PT-1009487715945476097-XYMIBMiMQj-beta; bdWikiBusinessUserGuid=fbwE4BTqik; TDS_SESSION=OTk1ZWIzMmEtZDcwMi00ZmY4LTg5YjAtM2JkMDFhNDRhNThj; crosgwusercred=YgOFGdHiaaUnSNHGXmclPtInbUo1sWGHIMHFC7O1rBa7nO9qW6csAy1MsvsIbIq3AlfVSvaI9NsgDuXl3yX9pA4b708bc0f137f08c6b5c7682c8ec2c06; casgwusercred=Ykxm7OcKxrUX0HR9Rlid8xVa1l1xDYPsdfQLuL0Bo6q1ewoTH9j/wOA3VEnpEjjueWHVAtNOS+u8fE1SmkNV9ADVosNQLLcX8qIx6om03YfLDYo02H1b7NO1Y7SC/5soLDZlA1+Ngy1EbLkMBLCQeKvtAUUZVOCK3FIxUzmzNrY=; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1718801431; RT="z=1&dm=baidu-int.com&si=a3364eda-27f1-4d0a-89cf-0b42ea34a572&ss=lxmneh45&sl=j&tt=e7o&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf"',
    'Originalurl': 'https://cmsgo.baidu-int.com/static/muses-mis/index.html#/tv/pages?navId=1433&type=',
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

params = {
    'navId': '1433',
    'type': 'PatchWall',
}

response = requests.get(
    'https://cmsgo.baidu-int.com/muses-mis/launcher/page/getPageList',
    params=params,
    headers=headers,
)

pageInfos = response.json()['data']
yyRes = {}
for page in pageInfos:
    yyRes["{}".format(page['id'])] = {}
    for card in page['cards']:
        yyRes["{}".format(page['id'])][card["id"]] = card['name']

csvRes = []
for root, subdirs, files in os.walk("./"):
    for file in files:
        if file.startswith("wx") and file.endswith(".csv"):
            file_path = os.path.join(root, file)
            with open(file_path, 'r') as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0] == "event_day":
                        continue
                    pageId = None
                    for yy in yyRes.keys():
                        if yy in row[1]:
                            pageId = yy
                            break
                    cardName = None
                    if pageId != None:
                        if row[2] in yyRes[pageId].keys():
                            cardName = yyRes[pageId][row[2]]
                    
                    if cardName != None:
                        csvRes.append([row[0], row[3], "X9Pro",cardName,row[4],row[5],row[6],row[7]])
print(csvRes)
with open("wenxin.csv",'w',encoding='utf-8-sig',newline='') as f:
    writer = csv.writer(f)
    writer.writerows(csvRes)
    
csvRes