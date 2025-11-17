# -*- coding: UTF-8 -*-
import os
import pyperclip
import re
import shutil

def myrename(filename,skuid):
    flag = filename.find("流量来源详情-")
    if flag == -1:
        return

    filenameList = filename.split('-',1)
    newfileName = filenameList[0]+skuid+"-"+filenameList[1]
    try:
        os.rename(filename,newfileName)
    except Exception as e:
        print(e)
        print("Failed!")
    else:
        print("SUcess!")

if __name__=="__main__":
    skuIDList = ["686830385049","682988456443","613957454347","613645773221","587486564833","607525486713","628161225335","628689004987","628753795114","610081555783","614460219239","665736561727","673605929711","658716120796","650849465337","650849997633","653199592406","589974898356","642642000824","665333388864","663829988889","658380586302","673696024659","622187166788","626566489311","587897190754","592200199792","616555643930","595446372875","628482251512","623520233583","642825987657","614633879493","618044153446"]
    curPath = "./"
    crtDir = "flowsource"
    prefix = "【生意参谋平台】"
    shellFile = "./curl.sh"
    idx = 1
    
    while True:
        skuid = input('请输入SKUID:')
        if skuid == "quit":
            break
        
        if skuid == "start":
            cpData = skuIDList[0]
            print("下载进度：(%d/%d)拷贝skuID:(%s)到剪切板"%(idx,len(skuIDList),cpData))
            pyperclip.copy(cpData)
            continue
        
        if skuid not in skuIDList:
            print("skuid error")
            continue
        
        idx = skuIDList.index(skuid)
        idx = idx + 1
        
        if idx == len(skuIDList):
            print("skuID遍历完成，可以退出或重新输入SKUID")
            cpData = "quit"
        else:
            cpData = skuIDList[idx]
            print("下载进度：(%d/%d)拷贝skuID:(%s)到剪切板"%(idx,len(skuIDList),cpData))
        
        pyperclip.copy(cpData)
                
        for root, dirs, files in os.walk(curPath):
            # root 表示当前正在访问的文件夹路径
            # dirs 表示该文件夹下的子目录名list
            # files 表示该文件夹下的文件list
            # 遍历文件
            for f in files:
                filePath = os.path.join(root, f)
                myrename(filePath,skuid)
                
    #开始统计数据，转移文件，调用脚本
    fileList = os.listdir(curPath)
    skuIDCount = {}
    fileCnt = 0
    for fn in fileList:
        m = re.search("(\d+)-",fn)
        if m == None:
            continue
        fileCnt = fileCnt + 1
        skuid = m.group(1)
        cnt = skuIDCount.get(skuid,0)
        skuIDCount[skuid] = cnt+1
        
    print("共统计了《%d》个SKUID,全部文件数量:《%d》"%(len(skuIDCount),fileCnt))
        
    CntSkuID = {}
    for key,val in skuIDCount.items():
        skuList = CntSkuID.get(val,[])
        skuList.append(key)
        CntSkuID[val] = skuList

    print("各个skuID的数量如下：")
    for key,val in CntSkuID.items():
        print(key,"个文件的SKUID包括:",val)
        
    uploadFlag = input('是否开始执行:(Y|N)')
    if uploadFlag == "Y":
        #开始创建目录
        print("开始创建目录:%s"%crtDir)
        os.mkdir(crtDir)
        
        #开始拷贝数据
        for fn in fileList:
            if fn.startswith(prefix):
                shutil.move(fn,crtDir)
                
        #开始执行脚本
        shellRes = os.system(shellFile)
        print("shell结果:",shellRes)
    
    
