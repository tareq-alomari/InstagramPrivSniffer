"""
Copyright (c) 2025 obitouka
See the file 'LICENSE' for copying permission
"""

from curl_cffi import requests
from utils.colorPrinter import *
from datetime import datetime
import json
import re
from collections import Counter


def get_time():
    return datetime.now().strftime("%H:%M:%S")


def analyze_posts(username, export=False):
    """تحليل شامل لجميع منشورات الحساب"""
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t", 
        LIGHT_YELLOW_EX, f"Analyzing posts from @{username}..."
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
                RED, "[ERROR]",
                RED, "Failed to fetch data"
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
        
        # تحليل البيانات
        analysis = {
            "total_posts": len(edges),
            "videos": 0,
            "images": 0,
            "total_likes": 0,
            "total_comments": 0,
            "hashtags": [],
            "mentions": [],
            "locations": [],
            "post_times": [],
            "posts_data": []
        }
        
        for edge in edges:
            node = edge["node"]
            
            # نوع المحتوى
            if node.get("is_video"):
                analysis["videos"] += 1
            else:
                analysis["images"] += 1
            
            # الإعجابات والتعليقات
            likes = node.get("edge_liked_by", {}).get("count", 0)
            comments = node.get("edge_media_to_comment", {}).get("count", 0)
            analysis["total_likes"] += likes
            analysis["total_comments"] += comments
            
            # النص (Caption)
            caption_edges = node.get("edge_media_to_caption", {}).get("edges", [])
            caption = ""
            if caption_edges:
                caption = caption_edges[0].get("node", {}).get("text", "")
            
            # استخراج الهاشتاقات
            hashtags = re.findall(r'#(\w+)', caption)
            analysis["hashtags"].extend(hashtags)
            
            # استخراج الإشارات
            mentions = re.findall(r'@(\w+)', caption)
            analysis["mentions"].extend(mentions)
            
            # الموقع
            location = node.get("location")
            if location:
                analysis["locations"].append(location.get("name", ""))
            
            # وقت النشر
            timestamp = node.get("taken_at_timestamp", 0)
            if timestamp:
                dt = datetime.fromtimestamp(timestamp)
                analysis["post_times"].append({
                    "hour": dt.hour,
                    "day": dt.strftime("%A"),
                    "date": dt.strftime("%Y-%m-%d")
                })
            
            # بيانات المنشور
            analysis["posts_data"].append({
                "shortcode": node.get("shortcode", ""),
                "type": "video" if node.get("is_video") else "image",
                "likes": likes,
                "comments": comments,
                "caption": caption[:100] + "..." if len(caption) > 100 else caption,
                "timestamp": timestamp,
                "url": f"https://www.instagram.com/p/{node.get('shortcode', '')}"
            })
        
        # حساب المتوسطات
        analysis["avg_likes"] = analysis["total_likes"] / analysis["total_posts"]
        analysis["avg_comments"] = analysis["total_comments"] / analysis["total_posts"]
        analysis["engagement_rate"] = (analysis["total_likes"] + analysis["total_comments"]) / analysis["total_posts"]
        
        # أكثر الهاشتاقات استخداماً
        hashtag_counter = Counter(analysis["hashtags"])
        analysis["top_hashtags"] = hashtag_counter.most_common(10)
        
        # أكثر الإشارات
        mention_counter = Counter(analysis["mentions"])
        analysis["top_mentions"] = mention_counter.most_common(10)
        
        # أكثر أوقات النشر
        hour_counter = Counter([t["hour"] for t in analysis["post_times"]])
        analysis["best_hours"] = hour_counter.most_common(5)
        
        day_counter = Counter([t["day"] for t in analysis["post_times"]])
        analysis["best_days"] = day_counter.most_common(7)
        
        # عرض النتائج
        display_analysis(analysis, username)
        
        # تصدير إذا طُلب
        if export:
            from core.dataExporter import export_to_json
            export_to_json(analysis, username, "analysis")
        
        return analysis
        
    except Exception as e:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, "[ERROR] \t",
            RED, f"Failed to analyze posts: {str(e)}"
        )


def display_analysis(analysis, username):
    """عرض نتائج التحليل"""
    print()
    colorPrint(YELLOW, "=" * 120)
    colorPrint(YELLOW, " " * 45, GREEN, f"POST ANALYSIS - @{username}")
    colorPrint(YELLOW, "=" * 120, "\n")
    
    # إحصائيات عامة
    colorPrint(GREEN, "📊 General Statistics:\n")
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[TOTAL POSTS] \t",
        LIGHT_BLUE_EX, f"{analysis['total_posts']:,}"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[IMAGES] \t",
        LIGHT_BLUE_EX, f"{analysis['images']:,} ({analysis['images']/analysis['total_posts']*100:.1f}%)"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[VIDEOS] \t",
        LIGHT_BLUE_EX, f"{analysis['videos']:,} ({analysis['videos']/analysis['total_posts']*100:.1f}%)"
    )
    
    print()
    colorPrint(GREEN, "❤️ Engagement Statistics:\n")
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[TOTAL LIKES] \t",
        LIGHT_BLUE_EX, f"{analysis['total_likes']:,}"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[AVG LIKES] \t",
        LIGHT_BLUE_EX, f"{analysis['avg_likes']:,.0f}"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[TOTAL COMMENTS]",
        LIGHT_BLUE_EX, f"{analysis['total_comments']:,}"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[AVG COMMENTS] \t",
        LIGHT_BLUE_EX, f"{analysis['avg_comments']:,.0f}"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[ENGAGEMENT] \t",
        LIGHT_GREEN_EX, f"{analysis['engagement_rate']:,.0f} per post"
    )
    
    # أفضل الهاشتاقات
    if analysis['top_hashtags']:
        print()
        colorPrint(GREEN, "🏷️ Top Hashtags:\n")
        for i, (tag, count) in enumerate(analysis['top_hashtags'][:5], 1):
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                GREEN, f"[{i}] \t\t",
                LIGHT_BLUE_EX, f"#{tag} ",
                LIGHT_YELLOW_EX, f"({count} times)"
            )
    
    # أفضل الإشارات
    if analysis['top_mentions']:
        print()
        colorPrint(GREEN, "👥 Top Mentions:\n")
        for i, (mention, count) in enumerate(analysis['top_mentions'][:5], 1):
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                GREEN, f"[{i}] \t\t",
                LIGHT_BLUE_EX, f"@{mention} ",
                LIGHT_YELLOW_EX, f"({count} times)"
            )
    
    # أفضل أوقات النشر
    if analysis['best_hours']:
        print()
        colorPrint(GREEN, "⏰ Best Posting Hours:\n")
        for i, (hour, count) in enumerate(analysis['best_hours'], 1):
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                GREEN, f"[{i}] \t\t",
                LIGHT_BLUE_EX, f"{hour:02d}:00 ",
                LIGHT_YELLOW_EX, f"({count} posts)"
            )
    
    # أفضل أيام النشر
    if analysis['best_days']:
        print()
        colorPrint(GREEN, "📅 Best Posting Days:\n")
        for i, (day, count) in enumerate(analysis['best_days'][:5], 1):
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                GREEN, f"[{i}] \t\t",
                LIGHT_BLUE_EX, f"{day} ",
                LIGHT_YELLOW_EX, f"({count} posts)"
            )
    
    print()
    colorPrint(YELLOW, "=" * 120, "\n")
