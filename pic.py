import os
import requests
from PIL import Image

# os.makedirs('./image/', exist_ok=True)
# a=[
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/fd204142203b7b97fc403a1332e69229.jpg",
#     "https://newapp-pm-bj.cdn.bcebos.com/online/character/1698643965be22b5ef8dd6171537f57b1f41a2cbf0.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2023-09/cda65de3787752b69f5390cfcb3ece1e.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/7c46aa0d9702e8f03af1894817ca6d8e.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2023-06/9358b353a0f1ff7da3fa455b5b95a55d.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/f76778090d6cfafc532fb38405381e38.png",
#     "https://newapp-pm-bj.cdn.bcebos.com/online/character/16988184893e158a6fa2a47691d10a41fd863d0ca3.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/4914c4eee441a799c68ff109788b5b9e.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/89fa1e3eff98af2631a2536be23f1875.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2023-10/f5ce1d8507d44ecac13efc6bb99fbf94.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2023-09/5b94a98be1f2b6a450552f98a2688c97.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/fc79aa13b0f483a06b01a9b43b54f916.jpg",
#     "https://newapp-pm-bj.cdn.bcebos.com/online/2023/10/9/gVIFCLFG2R2YtX_tFprRkw/9cea4010f74613280c88ae4936076e8b.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/1b16e1e1ac9ee3a615f71a9711d883eb.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/9c8298dbd780b772c044570fe629bf73.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/ee696cafbc7633f9f339ecd1b6d019e0.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/955acd7892130e318c2a1f6a8adfc69d.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/6138b029d93d55b312e7f6b6b255067b.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/47ef8bfbf01ed94011f73c3e8b976ab4.png",
#     "https://newapp-pm-bj.cdn.bcebos.com/online/character/16994456708708a8289dccc1fc69f5d496b6aad3f7.png",
#     "https://newapp-pm-bj.cdn.bcebos.com/online/2023/09/30/_1c2xg_SSiUFL7izpMduzQ/d43530f20f1d14da910409f5f44f3953.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/cd2ec02723313533b42c679cd493cd13.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/154f9bbf018e2e2d6995d5eea62796ed.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2023-06/fd3ba34d7411abb580745bcb816e8683.jpg",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/17baaac3575945aa30fea548979248b9.jpg",
#     "https://newapp-pm-su.cdn.bcebos.com/online/character/1699961465e333931035ebbf3feb292460ccd12046.png",
#     "https://newapp-prompt.cdn.bcebos.com/bgimg/2024-05/6b6c5e256ca5f42d6bd0c4ca5c1d8a23.jpg"
# ]

# for i in a:
#     r=requests.get(i)
#     with open('./image/'+i.split('/')[-1],'wb') as f:
#         f.write(r.content)
        
def traverse_files(folder_path):
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            # 处理文件路径，例如打印文件路径
            image = Image.open(file_path)
            width, height = image.size
            if width == height:
                print(file_path,width,height)
                os.remove(file_path)
            
traverse_files("./image")