# -*- coding: UTF-8 -*-
"""
@author: liudie
@file: intervene.py
@time: 2024/01/12 16:30
@desc: 用于云端设备初始化时，cmsgo平台进行rid初始化
"""
import requests

origin = "https://cmsgo.baidu-int.com"
# cookie = 'UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; ssousername=liudie; jsdk-uuid=fe77de8a-488e-431a-946b-2e1c1d0f634f; crosssousername=liudie; Hm_lvt_822e11c38954ecab94ff3f058fe8c079=1704788354; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; session=29bba662-5661-4e34-b638-c78b9d9b80bd; AD_PLATFORM_ID=675af64738aeed88cf0d7068435328f1; SECURE_UUAP_P_TOKEN=PT-1008865010140528642-r2dp6yVacn-uuap; UUAP_P_TOKEN=PT-1008865010140528642-r2dp6yVacn-uuap; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1009487715945476097-XYMIBMiMQj-beta; UUAP_P_TOKEN_OFFLINE=PT-1009487715945476097-XYMIBMiMQj-beta; UUAP_S_TOKEN=ST-1009488104564482048-L9AJC-beta; TDS_SESSION=OTk1ZWIzMmEtZDcwMi00ZmY4LTg5YjAtM2JkMDFhNDRhNThj; crosgwusercred=YgOFGdHiaaUnSNHGXmclPvB5ff1hz6_KiopVXLupqWshz0IQ8dUrYN8Xms9yKX_2PTd0Y7H_HJKWPsjbaXveYQc922595fbb8c3f0dc48c0d8221a6c352; casgwusercred=Ykxm7OcKxrUX0HR9Rlid832V8mS4xFj4SN5g5VUQFt9QhAmOSahodM7RF5WhNHmGnnc6MHJ9otziDZrkxavDv3aGFMLTuTzrlR8qO+oCKMJ5I9QfNTZADHzen52bCm7GR8G2/21ooVtl8ZlHih9uyAKC1uPuVSNeNeYflauSfIo=; OSSID=1e769d13629f1524b0f93d5e18d99511; bdWikiBusinessUserGuid=fbwE4BTqik; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1719386612; RT="z=1&dm=baidu-int.com&si=a3364eda-27f1-4d0a-89cf-0b42ea34a572&ss=lxvhqxd5&sl=x&tt=g1b&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=nieu"'

cookie = 'UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; ssousername=liudie; jsdk-uuid=fe77de8a-488e-431a-946b-2e1c1d0f634f; crosssousername=liudie; Hm_lvt_822e11c38954ecab94ff3f058fe8c079=1704788354; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; session=29bba662-5661-4e34-b638-c78b9d9b80bd; AD_PLATFORM_ID=675af64738aeed88cf0d7068435328f1; SECURE_UUAP_P_TOKEN=PT-1008865010140528642-r2dp6yVacn-uuap; UUAP_P_TOKEN=PT-1008865010140528642-r2dp6yVacn-uuap; UUAP_S_TOKEN=ST-1009454511887933440-t5lZl-uuap; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1009487715945476097-XYMIBMiMQj-beta; UUAP_P_TOKEN_OFFLINE=PT-1009487715945476097-XYMIBMiMQj-beta; TDS_SESSION=OTk1ZWIzMmEtZDcwMi00ZmY4LTg5YjAtM2JkMDFhNDRhNThj; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1719215787; crosgwusercred=YgOFGdHiaaUnSNHGXmclPvB5ff1hz6_KiopVXLupqWshz0IQ8dUrYN8Xms9yKX_2PTd0Y7H_HJKWPsjbaXveYQc922595fbb8c3f0dc48c0d8221a6c352; casgwusercred=Ykxm7OcKxrUX0HR9Rlid832V8mS4xFj4SN5g5VUQFt9QhAmOSahodM7RF5WhNHmGnnc6MHJ9otziDZrkxavDv3aGFMLTuTzrlR8qO+oCKMJ5I9QfNTZADHzen52bCm7GR8G2/21ooVtl8ZlHih9uyAKC1uPuVSNeNeYflauSfIo=; OSSID=1e769d13629f1524b0f93d5e18d99511; bdWikiBusinessUserGuid=fbwE4BTqik; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1719386803; RT="z=1&dm=baidu-int.com&si=a3364eda-27f1-4d0a-89cf-0b42ea34a572&ss=lxvibwbg&sl=0&tt=0&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=l0tj&nu=9y8m6cy&cl=16mpl"'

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
                    ("小度在家8C通力移动版", "dm6AB94D2BE3A5D65D", "FSLTF005PN1woattGzOXEfa3xDg1slL8", 
                        "40a664b0f5ea29a895efb9a24f0712e8"), 
                ],
                "target":"dmF4DB86392284AA0D",
            }
        ]

    for item in items:  # 修改了这里的变量名，从 infos 变更为 items
        for info in item["info"]:
            print(info[0], info[1], info[2], info[3], item["module"], item["target"])
            run(info[0], info[1], info[2], info[3], item["module"], item["target"])
