# -*- coding: UTF-8 -*-
"""
@author: liudie
@file: intervene.py
@time: 2024/01/15 20:30
@desc: 用于云端设备初始化时，进行cmsgo屏保初始化
"""
import json
import requests

class ScreenSaver(object):
    """
    用于打平通用池和独立池
    """
    def __init__(self, baseRid, targetRid, cookie, origin):
        """
        初始化函数，存储rid信息
        """
        self.baseRid = baseRid
        self.targetRid = targetRid
        self.cookie = cookie
        self.origin = origin
        self.poolTypes = ["GENERAL","INDEPENDENT"]

    def Initialize(self,poolType):
        """
        同步卡片
        """
        headers = {
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'Content-Type': 'application/json',
            'Cookie': self.cookie,
            'Origin': self.origin,
            'Pragma': 'no-cache',
            'Referer': self.origin + '/universe/',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin',
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, ' + \
                'like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'X-Requested-With': 'XMLHttpRequest',
            'X-Universe-Referer': self.origin + '/universe/#/cmsgo/rid-manager/screensaver-rid',
            'client-id': '',
            'device-id': '',
            'sec-ch-ua': '"Google Chrome";v="119", "Chromium";v="119", "Not?A_Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"macOS"',
        }

        json_data = {
            'base_rid': self.baseRid,
            'pool_type': poolType,
            'target_rid': self.targetRid,
        }

        response = requests.post(
            self.origin + '/api/v1/screensaver/terminal/initialize',
            headers=headers,
            json=json_data,
        )

    def run(self):
        """
        Args:
            无参数
        Returns:
            无返回值
        """
        for poolType in self.poolTypes:
            self.Initialize(poolType)


if __name__ == "__main__": 
    targetRids = ["06a681681956685156de2ecd5c2e0d43", "d2c5d65358d1c6d733e3a6abfa1832cb",
        "9b5a456adfbe5dcd03a02835198d5668", "f96611f56e53639f2c5a424ab25204be"]
    baseRid = "aeca1cc9500a519dd8bcc987c352a78e"
    cookie = 'UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN=1539210f' + \
        '5aa03fe6f0a9b1847c1181de; ssousername=liudie; jsdk-uuid=fe77de8a-488e-431a-946b-2e1c1' + \
        'd0f634f; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; crosssousername=liudie; SECURE_UUAP_P_TO' + \
        'KEN=PT-951485963644731394-AlxJDLBsmy-uuap; UUAP_P_TOKEN=PT-951485963644731394-AlxJDLB' + \
        'smy-uuap; UUAP_S_TOKEN=ST-951509311435087873-u3YlZ-uuap; Hm_lvt_822e11c38954ecab94ff3' + \
        '058fe8c079=1704788354; Hm_lpvt_822e11c38954ecab94ff3f058fe8c079=1704788354; Hm_lvt_4f' + \
        'fef2c21cca37a97aeb139e5259f733=1704972310; OSSID=1e769d13629f1524b0f93d5e18d99511; bd' + \
        'WikiBusinessUserGuid=fbwE4BTqik; crosgwusercred=74078OQuKYIa9xXm1GCZd22JQ1PzqrcdzTt0F' + \
        'L4R4CO42mp00ONWRsEw__WtwAzSqUVf1GKMftFYHLYU374RWg94ac4844b32743bc6def7f11493e1967; ca' + \
        'sgwusercred=pKKhYW337KBK9Ua3Ocscfs86IGwmb6TPByWfHfcDW1Pc0f0Vy+WAPqhFGHG/gyhN8wPAnvTWy' + \
        'aV5er7Px9PnwcRmaikWK+/KxFhPSVwVK4vkGQnEFYj3uESdeb6g38RxROPfRcM3CVRv2FSp+aiznZ9C+k8bvD' + \
        'fMHtVqDj1Ym7Y=; SECURE_UUAP_P_TOKEN_OFFLINE=PT-953657199515979777-jG2Vg5jHkd-beta; UU' + \
        'AP_P_TOKEN_OFFLINE=PT-953657199515979777-jG2Vg5jHkd-beta; Hm_lpvt_4ffef2c21cca37a97ae' + \
        'b139e5259f733=1705301723; RT="z=1&dm=baidu-int.com&si=e3861dee-96d1-4f95-a0ba-4d744c7' + \
        'e3eb3&ss=lrekfnp8&sl=6&tt=45j&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Fty' + \
        'pe%3Dperf&ld=6w3m"'

    origin = "https://cmsgo.baidu-int.com"
    for tid in targetRids:
        contrast = ScreenSaver(baseRid, tid, cookie, origin)
        contrast.run()


