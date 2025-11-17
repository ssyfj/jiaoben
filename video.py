import subprocess
import os

def extract_frames_from_video(video_path, output_folder):
    # 创建输出文件夹（如果不存在）
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    # FFmpeg命令用于提取帧
    command = [
        'ffmpeg',
        '-i', video_path,          # 输入视频文件
        os.path.join(output_folder, 'frame_%04d.png')  # 输出文件格式
    ]
    
    # 运行FFmpeg命令
    subprocess.run(command, check=True)
    
# 使用示例
video_file = './video/29665330175-1-192.mp4'
output_dir = './video/target2'
extract_frames_from_video(video_file, output_dir)