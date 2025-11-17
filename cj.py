import os
from PIL import Image
 
def resize_image(input_image_path, output_image_path, size):
    with Image.open(input_image_path) as image:
        resized_image = image.resize(size)
        resized_image.save(output_image_path)
 
# 使用示例
 
def traverse_files(folder_path):
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            newFile = file.split(".")[0]+"-new.jpg"
            file_path = os.path.join(root, file)
            resize_image(file_path,os.path.join(root, newFile),(1280, 720))
            # 处理文件路径，例如打印文件路径
            print(file_path)
            

if __name__ == "__main__":

    # resize_image('original_image.jpg', 'resized_image.jpg', (1280, 720))
    traverse_files("./1920_1080")