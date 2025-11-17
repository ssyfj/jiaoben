import json

def getAllInfo():
    # 打开并读取JSON文件
    with open('wall.json', 'r', encoding='utf-8') as file:
        # 使用json.load()解析JSON文件
        data = json.load(file)

    originIds = []
    for rule in  data['rules']:
        originIds.extend(rule['config']["wallpaper_ids"])
        
    resIds = {}
    for oid in  originIds:
        resIds[data["data_set"][oid]["id"]] = data["data_set"][oid]["title"]
        
    # print(resIds)
    # print(resIds.keys())
    
    res = []
    a=["1730432012990","1","1730443596950","1044","1730444107168","4","1730444649840","28","1730444678903","39","1735547402633","3","221103170801639189","44992","221103170801639191","3385","221103170801639192","15704","221103170801639193","5950","221103170801639194","94035","221103170801639195","3920","221103170801639196","3619","221103170801639197","1809","221103170801639198","2075","221103170801639199","5685","221103170801639200","7191","221103170801639201","2764","221103170801639202","3692","221103170801639203","290","221103170801639204","2326","221103170801639205","296"]
    for i in range(int(len(a)/2)):
        res.append([a[2*i],resIds[a[2*i]],a[2*i+1]])
    print(res)
    
if __name__ == "__main__":
    getAllInfo()
