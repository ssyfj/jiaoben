import os
import json
from pathlib import Path
import requests
import time
import copy


headers = {
    'Accept': '*/*',
    # 'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
    'User-Agent': 'com.jqtry.jianqu/1.0.0 (iPhone 16 Pro;iOS 18.4;Scale/3.0)',
    # requests won't add a boundary if this header is set when you pass files=
    # 'content-type': 'multipart/form-data',
    'device-id': '67B6FBF6-8D50-486E-A310-6387921BEF00',
    'sign': '84c0d37c39c79ed9c1c1b4dcd2fd2e27a2bf965af302e2fefe7827a80d449a61',
    'time': '1763365442',
}


def upload_batch_images(image_paths, api_url="https://www.jqtry.com/api/uploadbatch"):
    """
    批量上传图片到服务器
    
    Args:
        image_paths: 图片路径列表
        api_url: 上传接口地址
    
    Returns:
        响应结果
    """
    # 检查文件是否存在
    files_to_upload = []
    for path in image_paths:
        if not os.path.exists(path):
            print(f"警告: 文件不存在 - {path}")
            continue
        
        if not os.path.isfile(path):
            print(f"警告: 不是文件 - {path}")
            continue
            
        files_to_upload.append(path)
    
    if not files_to_upload:
        print("错误: 没有有效的图片文件可上传")
        return None
    
    print(f"准备上传 {len(files_to_upload)} 个文件...")
    
    # 构建multipart/form-data请求
    files = []
    try:
        for idx, file_path in enumerate(files_to_upload):
            # 打开文件并添加到files列表
            # 注意：键名使用 'files[]' 以支持数组形式
            file_obj = open(file_path, 'rb')
            filename = os.path.basename(file_path)
            files.append(('files[]', (filename, file_obj, 'image/jpeg')))
            print(f"  [{idx+1}] {filename}")
        
        # 发送POST请求
        print(f"\n正在上传到: {api_url}")
        response = requests.post(api_url, files=files, headers=headers,timeout=30)
        
        # 输出响应信息
        print(f"\n响应状态码: {response.status_code}")
        print(f"响应头: {dict(response.headers)}")
        print(f"\n响应内容:")
        
        try:
            result = response.json()
            # import json
            # print(json.dumps(result, indent=2, ensure_ascii=False))
            return result["result"]["success_list"]
        except Exception as e:
            print(f"响应文本: {response.text}")
            return response.text
            
    except requests.exceptions.RequestException as e:
        print(f"请求错误: {e}")
        return None
    except Exception as e:
        print(f"发生错误: {e}")
        return None
    finally:
        # 关闭所有打开的文件
        for _, file_tuple in files:
            if len(file_tuple) > 1:
                file_tuple[1].close()

# /Users/liudie/Project/Spider_XHS/datas/media_datas

# 


# 'user_name',
# 'real_name',    // 后续单独修改，不通过此接口更新
# 'id_number',    // 后续单独修改，不通过此接口更新
# 'phone_number', // 后续单独修改，不通过此接口更新
# 'password',     // 单独接口处理，不通过此接口更新
# 'avator_media_id',
# 'profile_media_id',
# 'introduction',
# 'gender',
# 'birthday',
# 'city',
# 'school',
# 'industry'
allContries = [
  "阿富汗",
  "阿尔巴尼亚",
  "阿尔及利亚",
  "安道尔",
  "安哥拉",
  "安提瓜和巴布达",
  "阿根廷",
  "亚美尼亚",
  "澳大利亚",
  "奥地利",
  "阿塞拜疆",
  "巴哈马",
  "巴林",
  "孟加拉国",
  "巴巴多斯",
  "白俄罗斯",
  "比利时",
  "伯利兹",
  "贝宁",
  "不丹",
  "玻利维亚",
  "波斯尼亚和黑塞哥维那",
  "博茨瓦纳",
  "巴西",
  "文莱",
  "保加利亚",
  "布基纳法索",
  "布隆迪",
  "柬埔寨",
  "喀麦隆",
  "加拿大",
  "佛得角",
  "中非共和国",
  "乍得",
  "智利",
  "中国",
  "哥伦比亚",
  "科摩罗",
  "刚果（布）",
  "刚果（金）",
  "哥斯达黎加",
  "科特迪瓦",
  "克罗地亚",
  "古巴",
  "塞浦路斯",
  "捷克",
  "丹麦",
  "吉布提",
  "多米尼克",
  "多米尼加",
  "东帝汶",
  "厄瓜多尔",
  "埃及",
  "萨尔瓦多",
  "赤道几内亚",
  "厄立特里亚",
  "爱沙尼亚",
  "埃斯瓦蒂尼",
  "埃塞俄比亚",
  "斐济",
  "芬兰",
  "法国",
  "加蓬",
  "冈比亚",
  "格鲁吉亚",
  "德国",
  "加纳",
  "希腊",
  "格林纳达",
  "危地马拉",
  "几内亚",
  "几内亚比绍",
  "圭亚那",
  "海地",
  "洪都拉斯",
  "匈牙利",
  "冰岛",
  "印度",
  "印度尼西亚",
  "伊朗",
  "伊拉克",
  "爱尔兰",
  "以色列",
  "意大利",
  "牙买加",
  "日本",
  "约旦",
  "哈萨克斯坦",
  "肯尼亚",
  "基里巴斯",
  "朝鲜",
  "韩国",
  "科威特",
  "吉尔吉斯斯坦",
  "老挝",
  "拉脱维亚",
  "黎巴嫩",
  "莱索托",
  "利比里亚",
  "利比亚",
  "列支敦士登",
  "立陶宛",
  "卢森堡",
  "马达加斯加",
  "马拉维",
  "马来西亚",
  "马尔代夫",
  "马里",
  "马耳他",
  "马绍尔群岛",
  "毛里塔尼亚",
  "毛里求斯",
  "墨西哥",
  "密克罗尼西亚",
  "摩尔多瓦",
  "摩纳哥",
  "蒙古",
  "黑山",
  "摩洛哥",
  "莫桑比克",
  "缅甸",
  "纳米比亚",
  "瑙鲁",
  "尼泊尔",
  "荷兰",
  "新西兰",
  "尼加拉瓜",
  "尼日尔",
  "尼日利亚",
  "北马其顿",
  "挪威",
  "阿曼",
  "巴基斯坦",
  "帕劳",
  "巴拿马",
  "巴布亚新几内亚",
  "巴拉圭",
  "秘鲁",
  "菲律宾",
  "波兰",
  "葡萄牙",
  "卡塔尔",
  "罗马尼亚",
  "俄罗斯",
  "卢旺达",
  "圣基茨和尼维斯",
  "圣卢西亚",
  "圣文森特和格林纳丁斯",
  "萨摩亚",
  "圣马力诺",
  "圣多美和普林西比",
  "沙特阿拉伯",
  "塞内加尔",
  "塞尔维亚",
  "塞舌尔",
  "塞拉利昂",
  "新加坡",
  "斯洛伐克",
  "斯洛文尼亚",
  "所罗门群岛",
  "索马里",
  "南非",
  "南苏丹",
  "西班牙",
  "斯里兰卡",
  "苏丹",
  "苏里南",
  "瑞典",
  "瑞士",
  "叙利亚",
  "塔吉克斯坦",
  "坦桑尼亚",
  "泰国",
  "多哥",
  "汤加",
  "特立尼达和多巴哥",
  "突尼斯",
  "土耳其",
  "土库曼斯坦",
  "图瓦卢",
  "乌干达",
  "乌克兰",
  "阿联酋",
  "英国",
  "美国",
  "乌拉圭",
  "乌兹别克斯坦",
  "瓦努阿图",
  "梵蒂冈",
  "委内瑞拉",
  "越南",
  "也门",
  "赞比亚",
  "津巴布韦"
]


from datetime import datetime, timedelta
import random

def getRandomDate(date_str, date_format="%Y-%m-%dT%H:%M:%S", startDay=100, endDay=1000):
    # 1. 将字符串转换为datetime对象
    # date_str = "2025-11-11T16:02:59"
    # 解析格式：%Y-%m-%dT%H:%M:%S（匹配"年-月-日T时:分:秒"）
    original_date = datetime.strptime(date_str, date_format)
    # print(f"原始日期：{original_date}")

    # 2. 生成100-1000之间的随机天数（向前走即往过去，用减法）
    random_days = random.randint(startDay, endDay)
    # print(f"随机向前调整的天数：{random_days}天")

    # 3. 计算调整后的日期（原始日期 - 随机天数）
    adjusted_date = original_date - timedelta(days=random_days)
    # print(f"调整后的日期：{adjusted_date}")

    # （可选）转换为字符串格式输出（保持与原始格式一致）
    result = adjusted_date.strftime("%Y-%m-%d")
    # adjusted_date_str = adjusted_date.strftime("%Y-%m-%dT%H:%M:%S")
    # print(f"调整后的日期（字符串格式）：{result}")
    return result    

import hashlib

def file_md5(file_path: str, chunk_size: int = 8192) -> str:
    """
    计算单个文件的MD5哈希值（分块读取，适合大文件）
    :param file_path: 文件完整路径
    :param chunk_size: 分块大小（默认8KB，可根据文件大小调整）
    :return: MD5值（16进制字符串）或错误信息
    """
    md5 = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            # 分块读取文件内容，避免一次性加载大文件到内存
            while chunk := f.read(chunk_size):
                md5.update(chunk)
        return md5.hexdigest()
    except Exception as e:
        return f"[错误] 无法计算：{str(e)}"  # 处理权限不足、文件损坏等异常

def get_xhs_users_info(filepath):
    # 获取当前目录下的json
    target_path = Path(filepath)
    posts = []
    for item in target_path.iterdir():  # 仅遍历目标目录的直接条目
        if item.is_dir():
            posts.append(str(item.resolve()))


    # json加载文件
    effective_users = []
    user_temp = {
        "user_name": "",
        "real_name": "",
        "id_number": "",
        "phone_number": "",
        "password": "",
        "avator_media_id": 0,
        "avator_media_path": "",
        "profile_media_id": 0,
        "profile_media_path": "",
        "introduction": "",
        "gender": 0,
        "country": "",
        "province":"",
        "city":"",
        "school": "",
        "industry": "",
        "create_time": "",
    }

    # 开始遍历所有帖子
    allUploadTime = []
    for post in posts:
        postInfo = {}
        postInfoPath = os.path.join(post, "info.json")
        with open(postInfoPath, 'r', encoding='utf-8') as f:
            postInfo = json.load(f)
            
        postCommentPath = os.path.join(post, "comments")
        allCommentImgs = []
        with os.scandir(postCommentPath) as entries:
            for entry in entries:
                # 仅保留文件（排除目录、符号链接等）
                if entry.is_file(follow_symlinks=False):
                    allCommentImgs.append(entry.path)  
            
        uploadTime = postInfo["upload_time"]
        allUploadTime.append(uploadTime)
        # 先处理帖子评论的用户
        if "comments" in postInfo:
            allComments = []
            for comment in postInfo["comments"]:
                allComments.append(comment)
                if "sub_comments" in comment:
                    for subComment in comment["sub_comments"]:
                        allComments.append(subComment)
                        
            for comment in allComments:
                user_info = copy.deepcopy(user_temp)
                user_info["user_name"] = comment["user_info"]["nickname"]
                user_info["id_number"] = comment["user_info"]["user_id"]
                user_info["password"] = comment["user_info"]["user_id"]
                if "ip_location" in comment and comment["ip_location"] in allContries:
                    user_info["country"] = comment["ip_location"]
                else:
                    user_info["country"] = "中国"
                    
                    if "ip_location" in comment:
                        if comment["ip_location"].startswith("中国"):
                            user_info["province"] = comment["ip_location"][2:]
                        else:
                            user_info["province"] = comment["ip_location"]
                # if user_info["province"] in allContries:
                #     print(comment)
                user_info["create_time"] = getRandomDate(uploadTime, date_format="%Y-%m-%d %H:%M:%S",startDay=180, endDay=1800)
                
                for cimg in allCommentImgs:
                    if comment["user_info"]["user_id"] in cimg and "avatar":
                        user_info["avator_media_path"] = cimg
                    
                effective_users.append(user_info)
                
            
        cur_user_info = copy.deepcopy(user_temp)
        cur_user_info["user_name"] = postInfo["nickname"]
        cur_user_info["id_number"] = postInfo["user_id"]
        cur_user_info["password"] = postInfo["user_id"]
        
        cur_user_info["country"] = "中国"
        if "ip_location" in postInfo and postInfo["ip_location"] in allContries:
            cur_user_info["country"] = postInfo["ip_location"]
        else:
            cur_user_info["country"] = "中国"
            if "ip_location" in postInfo:
                if postInfo["ip_location"].startswith("中国"):
                    cur_user_info["province"] = postInfo["ip_location"][2:]
                else:
                    cur_user_info["province"] = postInfo["ip_location"]

        cur_user_info["create_time"] = getRandomDate(min(allUploadTime), date_format="%Y-%m-%d %H:%M:%S",startDay=180, endDay=1800)
        
        effective_users.append(cur_user_info)
        
    print(f"-----中间确认数量：{len(effective_users)}")
    effective_users_map = {}
    for eu in effective_users:
        effective_users_map[eu["id_number"]] = eu
        
    effective_users = list(effective_users_map.values())
    print(f"-----去重确认数量：{len(effective_users)}")
    
    for idx in range(len(effective_users)):
        if effective_users[idx]["user_name"].startswith("小红薯"):
            effective_users[idx]["user_name"] = effective_users[idx]["user_name"].replace("小红薯", "try")
            
        if "avator_media_path" in effective_users[idx]:
            filemd5 = file_md5(effective_users[idx]["avator_media_path"])
            flag, mediaId = upload_img(effective_users[idx]["avator_media_path"], "avator", filemd5, effective_users[idx]["id_number"])
            if not flag:
                raise Exception("头像上传失败:"+mediaId)
            effective_users[idx]["avator_media_id"] = mediaId
        else:
            filemd5 = "default_avator_md5"
            flag, mediaId = upload_img("", "avator", filemd5, effective_users[idx]["id_number"])
            if not flag:
                raise Exception("头像上传失败:"+mediaId)
            effective_users[idx]["avator_media_id"] = mediaId
        
        filemd5 = "default_profile_md5"
        flag, mediaId = upload_img("", "profile", filemd5, effective_users[idx]["id_number"])
        if not flag:
            raise Exception("头像上传失败:"+mediaId)
        effective_users[idx]["profile_media_id"] = mediaId
        print(effective_users[idx]["user_name"],"------处理完成-----")
            
    return effective_users


def get_xhs_users(path="/Users/liudie/Project/Spider_XHS/datas/media_datas"):
    first_level_subdirs = []
    for entry in os.scandir(path):  # scandir效率高于listdir，直接获取文件属性
        if entry.is_dir(follow_symlinks=False):  # 不跟随符号链接，仅认真实目录
            first_level_subdirs.append(os.path.join(path,entry.name))  # 存目录名，如"docs"

    allUsers = {}
    contries = []
    provinces = []
    print("总共有",len(first_level_subdirs),"用户发帖")
    idx = 1
    for fs in first_level_subdirs:
        print(f"---------------->处理第{idx}个用户帖子:{fs}")
        idx += 1
        # time.sleep(1)
        uslist = get_xhs_users_info(fs)
        print(f"共有{len(uslist)}个用户")
        for user in uslist:
            allUsers[user["id_number"]] = user
            contries.append(user["country"])
            provinces.append(user["province"])
    
    # print("contries", list(set(contries)))
    # print("provinces", list(set(provinces)))
    # print("effective_users", len(allUsers))
    au = list(allUsers.values())
    return au
    # print(len(au),au[100:120])
    # print(len(first_level_subdirs))
    # return first_level_subdirs

def get_weibo_pics(filepath, id):
    res = {}
    with os.scandir(filepath) as entries:
        for entry in entries:
            # 仅处理文件（排除目录、符号链接等）
            if entry.is_file(follow_symlinks=False) and id in entry.name:
                file_path = entry.path  # 文件完整路径
                fileSize = os.path.getsize(file_path)
                if fileSize == 0:
                    continue
                md5_value = file_md5(file_path)
                if md5_value not in res:
                    res[md5_value] = []
                res[md5_value].append(file_path)

    # 遍历获取到的所有文件
    ress = {}
    for key, values in res.items():
        # print(key,values)
        ress[key] = min(values)
        # ress.append(min(values))
        
    return ress

def upload_img(filepath, filetype, filemd5, id):
    mediadata = {}
    with open("./media.json", "r", encoding='utf-8') as f:
        mediadata = json.load(f)

    defaultdata = {}
    with open("./default.json", "r", encoding='utf-8') as f:
        defaultdata = json.load(f)

    filterImgMd5 = ["a72cd1074968e0dc4520632c1dbd801f","79c22a46d6fc1aa9e264a2c8037f0ec2"]
    
    if id not in mediadata:
        mediadata[id] = {}

    if filetype not in mediadata[id]:
        mediadata[id][filetype] = {}

    if filemd5 not in mediadata[id][filetype]:
        mediadata[id][filetype][filemd5] = ""

    if mediadata[id][filetype][filemd5] != "":
        return True, mediadata[id][filetype][filemd5]

    if filepath == None or filepath == "" or filemd5 in filterImgMd5:    # 从随机里面选择
        # print(filetype,"---987----")
        if filetype not in defaultdata:
            return False, "没有兜底图片"
        length = len(defaultdata[filetype])
        rl = random.randint(0, length-1)
        
        mediadata[id][filetype][filemd5] = defaultdata[filetype][rl]["url"]["id"]
    else:   # 上传文件
        # print("-----------------------6666-----------------------")
        # print(filepath)
        retInfo = upload_batch_images([filepath])
        # print(filepath,retInfo)
        mediadata[id][filetype][filemd5] = retInfo[0]["url"]["id"]

    # 写回json
    with open("./media.json", "w", encoding='utf-8') as f:
        json.dump(mediadata, f, ensure_ascii=False, indent=4)
        
    return True, mediadata[id][filetype][filemd5]

def get_weibo_users_info(filepath):
    users = []
    # 获取当前目录下的json
    target_path = Path(filepath)
    json_file = ""
    for item in target_path.iterdir():  # 仅遍历目标目录的直接条目
        # 条件：是文件（非目录） + 扩展名是 .json（区分大小写）
        if item.is_file() and item.suffix == ".json":
            json_file = str(item.resolve())
            
    # json加载文件
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
        users.append(data["user"])
        
        for weibo in data["weibo"]:
            for comment in weibo["comments"]:
                if "location" not in comment["user"].keys() or comment["user"]["location"] == "":
                    comment["user"]["location"] = comment["source"][2:]
                    comment["user"]["comment_create"] = weibo["created_at"]
                users.append(comment["user"])
            
    effective_users = []
    for user in users:
        if user["verified"] == True:
            continue

        if user["screen_name"] in ["吃过罗伯特"]:
            continue
        
        if "AI" in user["location"]:
            continue
                
        gender = 0
        if user["gender"] == "m":
            gender = 1
        elif user["gender"] == "f":
            gender = 2
        
        locations = user["location"].split(" ")
        country = ""
        province = ""
        city = ""
        if "海外" in locations and len(locations) > 1:
            country = locations[1]
        elif "海外" in locations and len(locations) == 1:
            country = ""
        else:
            if locations[0] in allContries:
                country = locations[0]
            else:
                country = "中国"
                province = locations[0]
                if province == "其他":
                    province = ""
                if province.startswith("中国"):
                    province = province[2:]

                if len(locations) >= 2:
                    city = locations[1]

        education = ""
        if "education" in user.keys():
            education = user["education"]

        createTime = ""
        if "registration_time" in user.keys():
            createTime = user["registration_time"]
        else:
            createTime = getRandomDate(user["comment_create"])

        effUser = {
            "user_name": user["screen_name"],
            "real_name": "",
            "id_number": str(user["id"]),
            "phone_number": "",
            "password": str(user["id"]),
            "avator_media_id": 0,
            "avator_media_path": "",
            "profile_media_id": 0,
            "profile_media_path": "",
            "introduction": user["description"],
            "gender": gender,
            "country": country,
            "province":province,
            "city":city,
            "school": education,
            "industry": "",
            "create_time": createTime,
        }
        
        avator_media_path = os.path.join(filepath,"img","用户头像图片")
        profile_media_path = os.path.join(filepath,"img","用户资料图片")
        print("--------------------------------------")
        print(avator_media_path)
        print("--------------------------------------")
        
        avatorInfo = get_weibo_pics(avator_media_path, effUser["id_number"])
        profileInfo =  get_weibo_pics(profile_media_path, effUser["id_number"])


        # if effUser["id_number"] == "7940041309":
        #     print(filepath)
        #     print(user)
        #     print(avatorInfo)
        #     print(profileInfo)
        #     exit(0)
        
        if len(avatorInfo) == 0:
            avatorInfo["default_avator_md5"] = ""

        if len(profileInfo) == 0:
            profileInfo["default_profile_md5"] = ""
                
        for filemd5, tfilepath in avatorInfo.items():
            effUser["avator_media_path"] = tfilepath
            flag, mediaId = upload_img(effUser["avator_media_path"], "avator", filemd5, effUser["id_number"])
            if not flag:
                raise Exception("头像上传失败:"+mediaId)
            effUser["avator_media_id"] = mediaId
            break

        for filemd5, tfilepath in profileInfo.items():
            effUser["profile_media_path"] = tfilepath
            flag, mediaId = upload_img(effUser["profile_media_path"], "profile", filemd5, effUser["id_number"])
            if not flag:
                raise Exception("主页图片上传失败:"+mediaId)
            effUser["profile_media_id"] = mediaId
            break
        
        # effUser["avator_media_path"] = get_weibo_pics(avator_media_path, effUser["id_number"])
        # effUser["profile_media_path"] = get_weibo_pics(profile_media_path, effUser["id_number"])

        # 进行图片上传，写入media.json
        # flag, mediaId = upload_img(effUser["avator_media_path"], "avator", effUser["id_number"], effUser["id_number"])

        # 处理图片（头像和简介图片）
        # if user["screen_name"] == "不夏夏夏夏夏":
        #     print(user)
        #     exit(0)
        effective_users.append(effUser)

    return effective_users
        

def get_weibo_users(path="/Users/liudie/Project/weibo-crawler/weibo"):
    # 遍历所有目录
    first_level_subdirs = []
    for entry in os.scandir(path):  # scandir效率高于listdir，直接获取文件属性
        if entry.is_dir(follow_symlinks=False):  # 不跟随符号链接，仅认真实目录
            # print(entry.name)
            first_level_subdirs.append(os.path.join(path,entry.name))  # 存目录名，如"docs"

    allUsers = {}
    contries = []
    provinces = []
    for fs in first_level_subdirs:
        uslist = get_weibo_users_info(fs)
        for user in uslist:
            allUsers[user["id_number"]] = user
            contries.append(user["country"])
            provinces.append(user["province"])
    
    # print("contries", list(set(contries)))
    # print("provinces", list(set(provinces)))
    # print("effective_users", len(allUsers))
    au = list(allUsers.values())
    print(len(au),au[100:120])
    return au

def mollac_phone(allPhones, userPhones):
    candidates = list(set(allPhones) - set(userPhones))
    if len(candidates) == 0:
        return False, None
    
    idx = random.randint(0, len(candidates)-1)
    return True, candidates[idx]

def mock_phone_numbers(users):
    # 先获取所有的手机号
    provinceMap = {}
    allPhones = []
    with open('phone.txt','r',encoding='utf-8') as f:
        for line in f.readlines():
            line = line.strip()
            phoneInfo = line.split("\t")
            if len(phoneInfo) == 0:
                continue
            
            if len(phoneInfo) == 4:
                if phoneInfo[2] not in provinceMap.keys():
                    provinceMap[phoneInfo[2]] = []
                provinceMap[phoneInfo[2]].append(phoneInfo[0])
            
            allPhones.append(phoneInfo[0])
    print("--------total phones: ", len(allPhones))
    # 已经分配过的手机号信息
    usedPhoneNumbers = {}
    with open("phone.json",'r',encoding='utf-8') as f:
        usedPhoneNumbers = json.load(f)
        
    print("--------usedPhoneNumbers phones: ", len(usedPhoneNumbers))
    # 分配有城市信息的用户
    proviceUsers = []
    noProviceUsers = []
    for user in users:
        if user["province"] != "":
            proviceUsers.append(user)
        else:
            noProviceUsers.append(user)
            
    print(f"--------proviceUsers: {len(proviceUsers)} ------noProviceUsers: {len(noProviceUsers)}", )
    
    # 先按城市分配
    print("---------开始按城市分配：",len(proviceUsers))
    for user in proviceUsers:
        print(f"---------为{user['user_name']}分配手机号")
        if user["id_number"] in usedPhoneNumbers.keys():
            print(f"---------为{user['user_name']}分配手机号失败，已经分配过了")
            continue

        if user["province"] not in provinceMap.keys():
            noProviceUsers.append(user)
            print(f"---------为{user['user_name']}分配手机号失败，省份不存在，后续单独分配")
            continue
        
        flag, pn = mollac_phone(provinceMap[user["province"]], list(usedPhoneNumbers.values()))
        if flag == False:
            print(f"---------为{user['user_name']}分配手机号失败，省份手机号不足，后续单独分配")
            noProviceUsers.append(user)
            continue
        
        usedPhoneNumbers[user["id_number"]] = pn
        
    # 再按全局随机分配
    print("---------按城市分配完成，开始全局随机分配",len(noProviceUsers))
    for user in noProviceUsers:
        print(f"---------为{user['user_name']}分配手机号")
        if user["id_number"] in usedPhoneNumbers.keys():
            print(f"---------为{user['user_name']}分配手机号失败，已经分配过了")
            continue

        flag, pn = mollac_phone(allPhones, list(usedPhoneNumbers.values()))
        if flag == False:
            raise Exception("手机号分配失败,数量不足")
        
        usedPhoneNumbers[user["id_number"]] = pn
        
    print("---------按全局随机分配完成")
            
    with open("phone.json",'w',encoding='utf-8') as f:
        json.dump(usedPhoneNumbers, f, ensure_ascii=False)

    for user in users:
        user["phone_number"] = usedPhoneNumbers[user["id_number"]]
        
    return users

def get_all_users():
    all = []
    if os.path.exists("mock_user_data.json"):
        with open("mock_user_data.json", 'r', encoding='utf-8') as f:
            all = json.load(f)
    else:
        if os.path.exists("raw_user_data.json"):
            with open("raw_user_data.json", 'r', encoding='utf-8') as f:
                all = json.load(f)
        else:
            all.extend(get_weibo_users())
            all.extend(get_xhs_users())
            
            with open("raw_user_data.json", 'w', encoding='utf-8') as f:
                json.dump(all, f, ensure_ascii=False, indent=2)
            print("raw_user_data.json已生成")
        
        # 分配手机号
        print("------开始分配手机号-------")
        all = mock_phone_numbers(all)
        
        # 写入json
        with open("mock_user_data.json", 'w', encoding='utf-8') as f:
            json.dump(all, f, ensure_ascii=False, indent=2)
            
    return all

def sync_users(allUsers):
    for user in allUsers:
        username = user["user_name"]
        user["phone_number"] = "+86" + user["phone_number"] 
        response = requests.post('https://www.jqtry.com/api/updateProfile', headers=headers, json=user)
        respJson = response.json()
        if respJson["status"] == 200:
            print(f"---------{username}更新成功")
        else:
            print(f"---------{username}更新失败"+str(respJson["message"]))

if __name__ == "__main__":
    # 第一步，分配手机号
    users = get_all_users()
    
    # 第二步，同步用户表
    sync_users(users[4374:])
    sync_users(users[4374:])
    