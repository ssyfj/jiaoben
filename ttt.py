#-*- coding: utf-8 -*-
# import cv2
from PIL import Image
import json
import os
import requests,subprocess
from moviepy import *
# from moviepy.editor import VideoFileClip
import sys

# with open('/Users/liudie/baidu/duer/screen-saver-bot-dict/music_effect.json') as f:
#     effects = json.load(f)

originDir = "./effects/origin/"
if not os.path.exists(originDir):
    os.makedirs(originDir)
    
# originData = {}
# for id, item in effects["data_set"].items():
#     if "player" not in item.keys() or "landscape_video_url" not in item["player"].keys():
#         continue
#     key = item["player"]["comment"]+id
#     originData[key] = {
#         "landscape_video_url":item["player"]["landscape_video_url"],
#         "portrait_video_url":item["player"]["portrait_video_url"],
#         "landscape_background_image_url": item["player"]["landscape_background_image_url"],
#         "portrait_background_image_url": item["player"]["portrait_background_image_url"],
#     }
    
#     for k, v in originData[key].items():
#         filename = key +"_" + "_".join(k.split("_")[0:-1]) +"."+ v.split(".")[-1]
#         print(filename)
#         if os.path.isfile(os.path.join(originDir,filename)):
#             print("已存在，跳过")
#         else:
#             with open(os.path.join(originDir,filename),'wb') as fp:
#                 response = requests.get(v)
#                 if response.status_code != 200:
#                     print("文件下载失败:",key)
#                     continue
#                 fp.write(response.content)


#开始获取图片资源，然后处理
targetDir = "./effects/target/"
if not os.path.exists(targetDir):
    os.makedirs(targetDir)

changeInfo = {}
for file_name in os.listdir(originDir):
    file_path = os.path.join(originDir, file_name)
    target_path = os.path.join(targetDir, file_name)
    videoKey = ".".join(file_name.split(".")[0:1])
    fileSize = os.stat(file_path).st_size/1024
    if videoKey not in changeInfo.keys():
        changeInfo[videoKey] = {}
        
    if fileSize > 1024:
        changeInfo[videoKey]["originSize"] = "%dMB"%(fileSize/1024)
    else:
        changeInfo[videoKey]["originSize"] = "%dKB"%fileSize
    
    #处理视频，ffmpeg转h265
    file_extension = file_name.split(".")[-1]
    if file_extension != "mp4":
        continue

    ffmpeg_command = [
        'ffmpeg',
        '-i', file_path,  # 输入文件
        '-c:v', 'libx265',  # 视频编码器
        '-crf', '28',       # 视频压缩质量
        '-b:v','2000k',     # 视频码率
        '-vtag', 'hvc1',   # 视频格式
        # '-an',              # 不输出音频
        target_path        # 输出文件
    ]
    result = subprocess.run(ffmpeg_command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    # 检查命令是否成功执行
    if result.returncode != 0:
        print("转换失败:", result.stderr.decode())
        continue 
    
    
    fileSize = os.stat(target_path).st_size/1024
    if fileSize > 1024:
        changeInfo[videoKey]["targetSize"] = "%dMB"%(fileSize/1024)
    else:
        changeInfo[videoKey]["targetSize"] = "%dKB"%fileSize
         
    
    #提取首帧作为封面
    imageKey = videoKey.replace("video","background_image")
    target_img = ".".join(target_path.split(".")[0:-1])+".webp"
    video_clip = VideoFileClip(file_path)
    first_frame = video_clip.get_frame(0)
    Image.fromarray(first_frame).save(target_img, "WEBP", quality=100)
    video_clip.close()
    
    fileSize = os.stat(target_img).st_size/1024
    if imageKey not in changeInfo.keys():
        changeInfo[imageKey] = {}
    if fileSize > 1024:
        changeInfo[imageKey]["targetSize"] = "%dMB"%(fileSize/1024)
    else:
        changeInfo[imageKey]["targetSize"] = "%dKB"%fileSize
    
    print("转换完成：", target_path)

print(changeInfo)