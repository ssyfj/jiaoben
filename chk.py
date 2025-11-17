import requests

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json;charset=UTF-8',
    'Cookie': 'UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; OSSID=1e769d13629f1524b0f93d5e18d99511; BDUSS=VRzTEtMRnYxRXVmOUp2WE14dE9MMDAwaFJ6ZHhtbVlQS3ZJVjQ0bFFSZ3l2Z3RuRVFBQUFBJCQAAAAAAAAAAAEAAAB4bwtcwejWvsvVw~oAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAADIx5GYyMeRma; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; HMACCOUNT=F16DA06AC285E10F; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1727262466; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1047106042017443841-KxkyDvM8RVRWwJkAHfJH-beta; UUAP_P_TOKEN_OFFLINE=PT-1047106042017443841-KxkyDvM8RVRWwJkAHfJH-beta; SECURE_UUAP_P_TOKEN=PT-1049981703930957824-89AFLQC2k4vQlPMHWnNZ-uuap; UUAP_P_TOKEN=PT-1049981703930957824-89AFLQC2k4vQlPMHWnNZ-uuap; UUAP_S_TOKEN=ST-1050364078750035969-fzKevNOmHEoYonRgef7F-uuap; bdWikiBusinessUserGuid=fbwE4BTqik; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1728458152; RT="z=1&dm=baidu-int.com&si=58dacfc4-d801-4ed7-a107-b7e84cf6ed34&ss=m21s9iyj&sl=2&tt=29z&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=1599"',
    'Origin': 'https://cmsgo.baidu-int.com',
    'Originalurl': 'https://cmsgo.baidu-int.com/static/muses-mis/index.html#/tv/effective_terminal_draft',
    'Pragma': 'no-cache',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'sec-ch-ua': '"Google Chrome";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}

def checkGroup():
    for i in range(769,804):
        json_data = {
            'id': i,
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

def checkClient():
    for i in range(255, 292):
        json_data = {
            'id': i,
            'check_status': {
                'name': '审核通过',
                'prop': 2,
            },
            'check_comment': '',
        }

        response = requests.post(
            'https://cmsgo.baidu-int.com/muses-mis/launcher/client/draft/check',
            headers=headers,
            json=json_data,
        )


if __name__ == '__main__':
    checkGroup()