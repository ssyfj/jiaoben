# -*- coding: UTF-8 -*-
"""
@author: liudie
@file: intervene.py
@time: 2024/01/15 20:30
@desc: 用于云端设备初始化时，外部技能查询
"""
import openpyxl

snlist = []
with open('x9_exp_voice.txt', 'r', encoding='utf-8') as file:
    # 使用 readlines() 读取所有行
    lines = file.readlines()
    for line in lines:
        sn = line.split("	")[0].strip()
        snlist.append(sn)
        
importTitles = ["Sn","clientid",	"vdeviceid"	,"备注"]
importDevices = []

bindTitles = ["设备sn号","标签 （用到的标签要先在标签列表中创建 多个标签之间用 英文逗号连接 ，示例： 机构,用户）"]
bindSns = []

for sn in snlist:
    importDevices.append([sn, "IChEi8YWbTknN2XfhNUWt7tlwQNYwNd7", "1101", ""])
    bindSns.append([sn, ""])
    
wb = openpyxl.Workbook()
ws = wb.active

# 写入标题行
ws.append(importTitles)

# 写入数据行
for device in importDevices:
    ws.append(device)

# 保存到文件
wb.save("importdevices2.xlsx")

wb = openpyxl.Workbook()
ws = wb.active

# 写入标题行
ws.append(bindTitles)

# 写入数据行
for device in bindSns:
    ws.append(device)

# 保存到文件
wb.save("bindsns2.xlsx")
