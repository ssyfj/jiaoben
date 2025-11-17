import requests

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json;charset=UTF-8',
    'Cookie': 'SECURE_UUAP_P_TOKEN=PT-1028993615035965441-owvjtNfHbx-uuap; UUAP_P_TOKEN=PT-1028993615035965441-owvjtNfHbx-uuap; UUAP_TRACE_TOKEN=1539210f5aa03fe6f0a9b1847c1181de; UUAP_S_TOKEN=ST-1028993615241486336-9GQSG-uuap; jsdk-user=luUaw7/W4ms8s4lSxlnWAA==; Hm_lvt_4ffef2c21cca37a97aeb139e5259f733=1723430081; HMACCOUNT=F16DA06AC285E10F; bdWikiBusinessUserGuid=fbwE4BTqik; OSSID=1e769d13629f1524b0f93d5e18d99511; SECURE_UUAP_P_TOKEN_OFFLINE=PT-1029775415521525760-xxvqZ3xJiQ-beta; UUAP_P_TOKEN_OFFLINE=PT-1029775415521525760-xxvqZ3xJiQ-beta; UUAP_TRACE_TOKEN_OFFLINE=1539210f5aa03fe6f0a9b1847c1181de; Hm_lpvt_4ffef2c21cca37a97aeb139e5259f733=1723536604; RT="z=1&dm=baidu-int.com&si=a3364eda-27f1-4d0a-89cf-0b42ea34a572&ss=lzsehtva&sl=1&tt=3p&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=51y"',
    'Origin': 'https://cmsgo.baidu-int.com',
    'Originalurl': 'https://cmsgo.baidu-int.com/static/muses-mis/index.html#/tv/merge_channel_draft',
    'Pragma': 'no-cache',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'sec-ch-ua': '"Not/A)Brand";v="8", "Chromium";v="126", "Google Chrome";v="126"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}

def check(id):
    json_data = {
        'id': id,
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
    print(response.json())
    
if __name__ == '__main__':

    for i in range(594, 663):
        check(i)