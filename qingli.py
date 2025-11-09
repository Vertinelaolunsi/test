#!/usr/bin/env python3
"""
自动整理下载文件夹，按文件类型分类
"""
import os
import shutil
from pathlib import Path

def organize_downloads(download_path="~/Downloads", target_base="~/Organized"):
    """整理下载文件夹"""
    download_path = Path(download_path).expanduser()
    target_base = Path(target_base).expanduser()
    
    # 文件类型分类
    categories = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
        'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx'],
        'Archives': ['.zip', '.rar', '.tar', '.gz'],
        'Code': ['.py', '.js', '.html', '.css', '.json', '.xml'],
        'Videos': ['.mp4', '.avi', '.mov', '.mkv'],
        'Audio': ['.mp3', '.wav', '.flac']
    }
    
    for file_path in download_path.iterdir():
        if file_path.is_file():
            # 获取文件后缀
            suffix = file_path.suffix.lower()
            
            # 找到对应的分类
            found_category = 'Others'
            for category, extensions in categories.items():
                if suffix in extensions:
                    found_category = category
                    break
            
            # 创建目标目录
            target_dir = target_base / found_category
            target_dir.mkdir(parents=True, exist_ok=True)
            
            # 移动文件
            try:
                shutil.move(str(file_path), str(target_dir / file_path.name))
                print(f"移动: {file_path.name} -> {found_category}/")
            except Exception as e:
                print(f"错误移动 {file_path.name}: {e}")

if __name__ == "__main__":
    organize_downloads()
