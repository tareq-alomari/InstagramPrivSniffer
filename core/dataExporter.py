"""
Copyright (c) 2025 obitouka
See the file 'LICENSE' for copying permission
"""

import json
import csv
from datetime import datetime
from utils.colorPrinter import *
import os


def get_time():
    return datetime.now().strftime("%H:%M:%S")


def export_to_json(data, username, export_type="info"):
    """تصدير البيانات إلى JSON"""
    try:
        # Create exports directory if not exists
        os.makedirs("exports", exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"exports/{username}_{export_type}_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[SUCCESS] \t",
            LIGHT_GREEN_EX, "Exported to JSON: ",
            LIGHT_BLUE_EX, filename
        )
        return filename
    except Exception as e:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, "[ERROR] \t",
            RED, f"Failed to export JSON: {str(e)}"
        )
        return None


def export_to_csv(data, username, export_type="info"):
    """تصدير البيانات إلى CSV"""
    try:
        os.makedirs("exports", exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"exports/{username}_{export_type}_{timestamp}.csv"
        
        # Handle different data structures
        if isinstance(data, dict):
            # Single record
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=data.keys())
                writer.writeheader()
                writer.writerow(data)
        elif isinstance(data, list):
            # Multiple records
            if data:
                with open(filename, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=data[0].keys())
                    writer.writeheader()
                    writer.writerows(data)
        
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[SUCCESS] \t",
            LIGHT_GREEN_EX, "Exported to CSV: ",
            LIGHT_BLUE_EX, filename
        )
        return filename
    except Exception as e:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, "[ERROR] \t",
            RED, f"Failed to export CSV: {str(e)}"
        )
        return None


def prepare_account_data_for_export(user_data):
    """تحضير بيانات الحساب للتصدير"""
    return {
        "username": user_data.get("username", "N/A"),
        "full_name": user_data.get("full_name", "N/A"),
        "biography": user_data.get("biography", "N/A"),
        "is_private": user_data.get("is_private", False),
        "is_verified": user_data.get("is_verified", False),
        "is_business": user_data.get("is_business_account", False),
        "followers_count": user_data.get("edge_followed_by", {}).get("count", 0),
        "following_count": user_data.get("edge_follow", {}).get("count", 0),
        "posts_count": user_data.get("edge_owner_to_timeline_media", {}).get("count", 0),
        "external_url": user_data.get("external_url", ""),
        "profile_pic_url": user_data.get("profile_pic_url_hd", ""),
        "user_id": user_data.get("id", ""),
        "category": user_data.get("category_name", ""),
        "exported_at": datetime.now().isoformat()
    }


def prepare_posts_data_for_export(edges):
    """تحضير بيانات المنشورات للتصدير"""
    posts = []
    for edge in edges:
        post = edge["node"]
        posts.append({
            "shortcode": post.get("shortcode", ""),
            "is_video": post.get("is_video", False),
            "owner_username": post.get("owner", {}).get("username", ""),
            "likes_count": post.get("edge_liked_by", {}).get("count", 0),
            "comments_count": post.get("edge_media_to_comment", {}).get("count", 0),
            "caption": post.get("edge_media_to_caption", {}).get("edges", [{}])[0].get("node", {}).get("text", ""),
            "timestamp": post.get("taken_at_timestamp", 0),
            "url": f"https://www.instagram.com/p/{post.get('shortcode', '')}",
            "display_url": post.get("display_url", "")
        })
    return posts
