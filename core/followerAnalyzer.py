"""
Copyright (c) 2025 obitouka
See the file 'LICENSE' for copying permission
"""

from curl_cffi import requests
from utils.colorPrinter import *
from datetime import datetime
import time


def get_time():
    return datetime.now().strftime("%H:%M:%S")


def fetch_followers(username, max_count=100):
    """جلب قائمة المتابعين (محدود بسبب قيود API)"""
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t", 
        LIGHT_YELLOW_EX, f"Fetching followers of @{username}..."
    )
    
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        YELLOW, "[NOTE] \t\t",
        YELLOW, "Instagram API limits follower access without authentication"
    )
    
    # هذه الميزة تحتاج authentication للوصول الكامل
    # يمكن فقط الحصول على العدد من المعلومات العامة
    
    try:
        url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}"
        headers = {
            "X-IG-App-ID": "936619743392459",
        }
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            user_data = response.json()["data"]["user"]
            followers_count = user_data.get("edge_followed_by", {}).get("count", 0)
            following_count = user_data.get("edge_follow", {}).get("count", 0)
            
            print()
            colorPrint(YELLOW, "=" * 120)
            colorPrint(YELLOW, " " * 45, GREEN, "FOLLOWERS INFO")
            colorPrint(YELLOW, "=" * 120, "\n")
            
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                GREEN, "[FOLLOWERS] \t",
                LIGHT_BLUE_EX, f"{followers_count:,}"
            )
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                GREEN, "[FOLLOWING] \t",
                LIGHT_BLUE_EX, f"{following_count:,}"
            )
            
            # حساب نسبة المتابعين
            if following_count > 0:
                ratio = followers_count / following_count
                colorPrint(
                    CYAN, f"[{get_time()}] \t",
                    GREEN, "[RATIO] \t",
                    LIGHT_GREEN_EX, f"{ratio:.2f}:1"
                )
            
            print()
            colorPrint(YELLOW, "=" * 120, "\n")
            
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                YELLOW, "[LIMITATION] \t",
                YELLOW, "Full follower list requires Instagram login"
            )
            
            return {
                "followers_count": followers_count,
                "following_count": following_count,
                "ratio": ratio if following_count > 0 else 0
            }
    except Exception as e:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, "[ERROR] \t",
            RED, f"Failed to fetch followers: {str(e)}"
        )


def calculate_engagement_rate(username):
    """حساب نسبة التفاعل"""
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t", 
        LIGHT_YELLOW_EX, f"Calculating engagement rate for @{username}..."
    )
    
    try:
        url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}"
        headers = {
            "X-IG-App-ID": "936619743392459",
        }
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            return None

        user_data = response.json()["data"]["user"]
        followers_count = user_data.get("edge_followed_by", {}).get("count", 0)
        edges = user_data["edge_owner_to_timeline_media"]["edges"]
        
        if not edges or followers_count == 0:
            return None
        
        total_engagement = 0
        post_count = len(edges)
        
        for edge in edges:
            node = edge["node"]
            likes = node.get("edge_liked_by", {}).get("count", 0)
            comments = node.get("edge_media_to_comment", {}).get("count", 0)
            total_engagement += likes + comments
        
        avg_engagement = total_engagement / post_count
        engagement_rate = (avg_engagement / followers_count) * 100
        
        print()
        colorPrint(YELLOW, "=" * 120)
        colorPrint(YELLOW, " " * 45, GREEN, "ENGAGEMENT ANALYSIS")
        colorPrint(YELLOW, "=" * 120, "\n")
        
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[FOLLOWERS] \t",
            LIGHT_BLUE_EX, f"{followers_count:,}"
        )
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[POSTS ANALYZED]",
            LIGHT_BLUE_EX, f"{post_count}"
        )
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[AVG ENGAGEMENT]",
            LIGHT_BLUE_EX, f"{avg_engagement:,.0f} per post"
        )
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[ENGAGEMENT RATE]",
            LIGHT_GREEN_EX, f"{engagement_rate:.2f}%"
        )
        
        # تقييم نسبة التفاعل
        if engagement_rate >= 10:
            rating = "Excellent 🔥"
            color = LIGHT_GREEN_EX
        elif engagement_rate >= 5:
            rating = "Very Good ✨"
            color = LIGHT_GREEN_EX
        elif engagement_rate >= 3:
            rating = "Good ✓"
            color = LIGHT_BLUE_EX
        elif engagement_rate >= 1:
            rating = "Average ○"
            color = LIGHT_YELLOW_EX
        else:
            rating = "Low ⚠"
            color = YELLOW
        
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[RATING] \t",
            color, rating
        )
        
        print()
        colorPrint(YELLOW, "=" * 120, "\n")
        
        return {
            "followers": followers_count,
            "posts_analyzed": post_count,
            "avg_engagement": avg_engagement,
            "engagement_rate": engagement_rate,
            "rating": rating
        }
        
    except Exception as e:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, "[ERROR] \t",
            RED, f"Failed to calculate engagement: {str(e)}"
        )
        return None
