# -*- coding: UTF-8 -*-
"""
@author: liudie
@file: intervene.py
@time: 2024/01/12 16:30
@desc: 用于云端设备初始化时，cmsgo平台进行rid初始化
"""
import requests

origin = "https://cmsgo.baidu-int.com"
cookie = 'UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; ssousername=liudie; jsdk-uuid=fe77de8a-488e-431a-946b-2e1c1d0f634f; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; UUAP_P_TOKEN_OFFLINE=PT-951068530628067328-MIUKhiAjO8-beta; crosssousername=liudie; SECURE_UUAP_P_TOKEN=PT-951485963644731394-AlxJDLBsmy-uuap; UUAP_P_TOKEN=PT-951485963644731394-AlxJDLBsmy-uuap; UUAP_S_TOKEN=ST-951509311435087873-u3YlZ-uuap; Hm_lvt_822e11c38954ecab94ff3f058fe8c079=1704788354; Hm_lpvt_822e11c38954ecab94ff3f058fe8c079=1704788354; crosgwusercred=74078OQuKYIa9xXm1GCZd-Pu2N9jFs3IL1DK967DogoU_REC9GUDM9g0JLUErERAfF17gPn08GjAX2JjGAwvXw686441549e704b72cf0461c36fd1c52b; casgwusercred=pKKhYW337KBK9Ua3OcscfsP0Rxfpn5xc8XsRi0TA35o+qmPTEMx+KlDELA1uHGV8lqShZoPwImCHMN547NOfO9fHtRcguZ/X3er35UQMLG0CBVODiNixLI6UDN7dzC/4b6xTG6Km5MFChfxcjd5zklqZgtSKnZqleN9g4PN/TNQ=; bdWikiBusinessUserGuid=fbwE4BTqik; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1704972310; OSSID=1e769d13629f1524b0f93d5e18d99511; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1705060328; RT="z=1&dm=baidu-int.com&si=e3861dee-96d1-4f95-a0ba-4d744c7e3eb3&ss=lrakw179&sl=3&tt=1np&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=b94"'

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Cookie': cookie,
    'Origin': origin,
    'Pragma': 'no-cache',
    'Referer': origin + '/universe/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)' + \
        ' AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'X-Universe-Referer': origin + '/universe/#/cmsgo/rid-manager/rid',
    'client-id': '',
    'device-id': '',
    'sec-ch-ua': '"Google Chrome";v="119", "Chromium";v="119", "Not?A_Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}

def getConfig(module, appid):
    """
        获取模块下的所有配置
    """
    params = {
        'page': '1',
        'pageSize': '20',
        'module': module,
        'appid': appid,
    }

    response = requests.get(origin + '/api/v1/common/rid/list', params=params, headers=headers)
    respJson = response.json()
    if response.status_code != 200 or respJson["data"] is None:
        return None
    
    if len(respJson["data"]) == 0:
        print("========== 未找到该模块下的配置 ==========")
        return None

    return respJson["data"][0]["config"]


def addRid(name, appid, clientid, rid, module, config=None):
    """
    Add RID to the system.

    :param name: The name of the RID.
    :param appid: The application ID associated with the RID.
    :param clientid: The client ID associated with the RID.
    :param rid: The RID to be added.
    :param module: The module to which the RID belongs.
    :param config: Optional configuration for the RID.
    :return: Response from the server.
    :raises: RequestsException if the request fails.
    """
    json_data = {
        'name': name,
        'module': module,
        'appid': appid,
        'clientid': clientid,
        'rid': rid,
        'config': config,
    }
    print(json_data)
    response = requests.post(
        origin + '/api/v1/common/rid/add',
        headers=headers,
        json=json_data,
    )
    print(response.json())
    return response

def run(name, appid, clientid, rid, modules, targetAppid, config=None):
    """
        针对设备，同步多个模块
    """
    for module in modules:
        if module == "screensaver":
            config = getConfig(module, targetAppid)
        print(module)
        addRid(name, appid, clientid, rid, module, config)

if __name__ == '__main__':
    items = [{
                "module": ["homecard", "screensaver", "skill"],
                "info": [
                    ("小度在家4K联通版", "dm119CFC9A457475E4", "5Hr28db5mGM0oNqDIgLhEYlKFwXzEQ7f", 
                        "06a681681956685156de2ecd5c2e0d43"), 
                    ("小度在家4K广电版", "dm3D11C5DA26E0320E", "p9wUqEzCDLxGiiItD2IEgOPSlG2EHjIt", 
                        "d2c5d65358d1c6d733e3a6abfa1832cb"),
                    ("小度在家4K移动版", "dmE81F8AE0BD5872D0", "TAyCbO6tU1uyTp7VC7oe3dNUz6LNUGhY", 
                        "9b5a456adfbe5dcd03a02835198d5668"),
                    ("小度在家4K电信版", "dmF36ADF56B3F51DC4", "OmF7ne9TBdRdjORQ9yCUZ9hEK0Xh1TeG", 
                        "f96611f56e53639f2c5a424ab25204be"), 
                ],
                "target":"dm5734804F5A87909F",
            }, {
                "module": ["skill"],
                "info": [
                    ("小度在家4K电信版_南京电信", "dmF36ADF56B3F51DC4", "OmF7ne9TBdRdjORQ9yCUZ9hEK0Xh1TeG", 
                        "7b4e0b4340ad63b1af5f53ae046e6645"),
                ],
                "target":"dm5734804F5A87909F",
            }
        ]

    for item in items:  # 修改了这里的变量名，从 infos 变更为 items
        for info in item["info"]:
            print(info[0], info[1], info[2], info[3], item["module"], item["target"])
            run(info[0], info[1], info[2], info[3], item["module"], item["target"])
