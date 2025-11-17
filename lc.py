import os

all_cuids = []

with open('./lc2.txt', 'r') as f:
    for line in f:
        items = line.split("	")
        all_cuids.append(items[0])

# 读取文件
res = []
with open('./lc1.txt', 'r') as f:
    for line in f:
        items = line.split("	")
        if items[0] in all_cuids:
            res.append(line)
            
with open('./lc1_new.txt', 'w') as f:
    for item in res:
        f.write("%s" % item)