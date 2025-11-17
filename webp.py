from PIL import Image
import os,sys
 
def convert_to_webp(input_image_path, output_image_path, quality=60):
    with Image.open(input_image_path) as image:
        image = image.convert('RGB')
        image.save(output_image_path, "WEBP", quality=quality)
 
 
def reverse_image(input_image_path,output_image_path):
    # 打开图像
    img = Image.open(input_image_path)  # 替换为你的图像路径
    flipped_img = img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    flipped_img.save(output_image_path)


def traverse_directory(path, format="WEBP"):
    for root, _, files in os.walk(path):
        # 遍历当前目录下的所有文件
        for file in files:
            file_path = os.path.join(root, file)
            print(file_path)
            if format == "WEBP":
                newFileName = '.'.join(file_path.split('.')[:-1])+".webp"
                newFileName = newFileName.replace("-","--")
                print(newFileName)
                convert_to_webp(file_path, newFileName)


def traverse_directory2(path):
    for root, _, files in os.walk(path):
        # 遍历当前目录下的所有文件
        for file in files:
            file_path = os.path.join(root, file)
            newFileName = '.'.join(file_path.split('.')[:-1])+"_r.webp"
            reverse_image(file_path, newFileName)
            
if __name__ == '__main__':
    path = sys.argv[1]
    # traverse_directory(path)
    traverse_directory2(path)
