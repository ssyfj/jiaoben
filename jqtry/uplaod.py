#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量上传图片测试脚本
用于测试 /api/uploadbatch 接口
"""

import requests
import os
from pathlib import Path


headers = {
    'Accept': '*/*',
    # 'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
    'User-Agent': 'com.jqtry.jianqu/1.0.0 (iPhone 16 Pro;iOS 18.4;Scale/3.0)',
    # requests won't add a boundary if this header is set when you pass files=
    # 'content-type': 'multipart/form-data',
    'device-id': '67B6FBF6-8D50-486E-A310-6387921BEF00',
    'sign': '351681e5d151509f330c6f7a489bb298b03f3203e269154731fc894684db52f1',
    'time': '1763178899',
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
            import json
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return result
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


def main():
    """主函数"""
    print("=" * 60)
    print("批量图片上传测试脚本")
    print("=" * 60)
    
    # 方式1: 使用项目中已有的图片
    # 从 tmp/20251103 目录获取图片
    tmp_dir = Path("../webp")
    if tmp_dir.exists():
        image_files = list(tmp_dir.glob("*.webp"))
        image_paths = [str(f) for f in image_files[:]]
        print(f"\n使用项目中的图片文件:")
    
    print("\n图片列表:")
    for idx, path in enumerate(image_paths, 1):
        exists = "✓" if os.path.exists(path) else "✗"
        print(f"  {idx}. [{exists}] {path}")
    
    # 执行上传
    print("\n" + "=" * 60)
    # 循环，步长为10
    for i in range(0, len(image_paths), 10):
        batch = image_paths[i:i + 10]
        print(f"\n开始上传第 {i // 10 + 1} 批次 (共 {len(image_paths) // 10} 批)")
        result = upload_batch_images(batch)
    
    print("\n" + "=" * 60)
    if result:
        print("上传完成！")
    else:
        print("上传失败！")
    print("=" * 60)


if __name__ == "__main__":
    main()