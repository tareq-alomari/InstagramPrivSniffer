"""
Copyright (c) 2025 obitouka
See the file 'LICENSE' for copying permission
"""

from curl_cffi import requests
from utils.colorPrinter import *
from datetime import datetime
import os
from concurrent.futures import ThreadPoolExecutor, as_completed


def get_time():
    return datetime.now().strftime("%H:%M:%S")


def download_all_media(username, media_type="all", max_count=None):
    """تحميل جميع الصور/الفيديوهات من حساب"""
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t", 
        LIGHT_YELLOW_EX, f"Fetching all media from @{username}..."
    )
    
    try:
        url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}"
        headers = {
            "X-IG-App-ID": "936619743392459",
        }
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                RED, f"[{response.status_code}] \t",
                RED, "[ERROR] \t",
                RED, "Failed to fetch account data"
            )
            return

        user_data = response.json()["data"]["user"]
        edges = user_data["edge_owner_to_timeline_media"]["edges"]
        
        if not edges:
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                YELLOW, "[INFO] \t\t",
                YELLOW, "No posts found"
            )
            return
        
        # Filter by media type
        filtered_media = []
        for edge in edges:
            node = edge["node"]
            is_video = node.get("is_video", False)
            
            if media_type == "all":
                filtered_media.append(node)
            elif media_type == "images" and not is_video:
                filtered_media.append(node)
            elif media_type == "videos" and is_video:
                filtered_media.append(node)
        
        # Limit count if specified
        if max_count:
            filtered_media = filtered_media[:max_count]
        
        total = len(filtered_media)
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[INFO] \t\t",
            LIGHT_GREEN_EX, f"Found {total} media files to download"
        )
        
        # Create download directory
        download_dir = f"downloads/{username}"
        os.makedirs(download_dir, exist_ok=True)
        
        # Download media
        downloaded = 0
        failed = 0
        
        for i, node in enumerate(filtered_media, 1):
            shortcode = node.get("shortcode", "")
            is_video = node.get("is_video", False)
            
            if is_video:
                media_url = node.get("video_url")
                ext = "mp4"
            else:
                media_url = node.get("display_url")
                ext = "jpg"
            
            if not media_url:
                failed += 1
                continue
            
            filename = f"{download_dir}/{shortcode}.{ext}"
            
            try:
                colorPrint(
                    CYAN, f"[{get_time()}] \t",
                    GREEN, f"[{i}/{total}] \t",
                    LIGHT_YELLOW_EX, f"Downloading {shortcode}.{ext}..."
                )
                
                r = requests.get(media_url, headers=headers)
                
                if r.status_code == 200:
                    with open(filename, "wb") as f:
                        f.write(r.content)
                    downloaded += 1
                    colorPrint(
                        CYAN, f"[{get_time()}] \t",
                        GREEN, "[SUCCESS] \t",
                        LIGHT_GREEN_EX, f"Downloaded {shortcode}.{ext}"
                    )
                else:
                    failed += 1
                    colorPrint(
                        CYAN, f"[{get_time()}] \t",
                        RED, f"[{r.status_code}] \t",
                        RED, f"Failed to download {shortcode}.{ext}"
                    )
            except Exception as e:
                failed += 1
                colorPrint(
                    CYAN, f"[{get_time()}] \t",
                    RED, "[ERROR] \t",
                    RED, f"Error downloading {shortcode}.{ext}"
                )
        
        # Summary
        print()
        colorPrint(YELLOW, "=" * 120)
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[SUMMARY] \t",
            LIGHT_GREEN_EX, f"Downloaded: {downloaded} | Failed: {failed} | Total: {total}"
        )
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[LOCATION] \t",
            LIGHT_BLUE_EX, f"Files saved in: {download_dir}/"
        )
        colorPrint(YELLOW, "=" * 120)
        
    except Exception as e:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, "[ERROR] \t",
            RED, f"Failed to download media: {str(e)}"
        )
