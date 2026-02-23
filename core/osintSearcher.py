"""
Copyright (c) 2025 obitouka
See the file 'LICENSE' for copying permission
"""

from curl_cffi import requests
from utils.colorPrinter import *
from datetime import datetime
import json


def get_time():
    return datetime.now().strftime("%H:%M:%S")


def search_username_across_platforms(username):
    """البحث عن اسم المستخدم في منصات مختلفة"""
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t", 
        LIGHT_YELLOW_EX, f"Searching for @{username} across platforms..."
    )
    
    print()
    colorPrint(YELLOW, "=" * 120)
    colorPrint(YELLOW, " " * 40, GREEN, "CROSS-PLATFORM USERNAME SEARCH")
    colorPrint(YELLOW, "=" * 120, "\n")
    
    platforms = {
        "Instagram": f"https://www.instagram.com/{username}",
        "Twitter/X": f"https://twitter.com/{username}",
        "Facebook": f"https://www.facebook.com/{username}",
        "TikTok": f"https://www.tiktok.com/@{username}",
        "LinkedIn": f"https://www.linkedin.com/in/{username}",
        "GitHub": f"https://github.com/{username}",
        "YouTube": f"https://www.youtube.com/@{username}",
        "Reddit": f"https://www.reddit.com/user/{username}",
        "Pinterest": f"https://www.pinterest.com/{username}",
        "Snapchat": f"https://www.snapchat.com/add/{username}",
        "Telegram": f"https://t.me/{username}",
        "Medium": f"https://medium.com/@{username}",
        "Twitch": f"https://www.twitch.tv/{username}",
        "Discord": f"https://discord.com/users/{username}",
        "Tumblr": f"https://{username}.tumblr.com"
    }
    
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t",
        LIGHT_YELLOW_EX, f"Checking {len(platforms)} platforms...\n"
    )
    
    found_count = 0
    
    for platform, url in platforms.items():
        try:
            # Quick check (HEAD request)
            response = requests.head(url, timeout=5, allow_redirects=True)
            
            if response.status_code == 200:
                found_count += 1
                colorPrint(
                    CYAN, f"[{get_time()}] \t",
                    GREEN, f"[✓ FOUND] \t",
                    LIGHT_GREEN_EX, f"{platform:15} ",
                    LIGHT_BLUE_EX, url
                )
            elif response.status_code == 404:
                colorPrint(
                    CYAN, f"[{get_time()}] \t",
                    RED, f"[✗ NOT FOUND] \t",
                    LIGHT_YELLOW_EX, f"{platform:15} ",
                    DIM, url
                )
            else:
                colorPrint(
                    CYAN, f"[{get_time()}] \t",
                    YELLOW, f"[? UNKNOWN] \t",
                    LIGHT_YELLOW_EX, f"{platform:15} ",
                    LIGHT_BLUE_EX, url,
                    YELLOW, f" (Status: {response.status_code})"
                )
        except Exception as e:
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                YELLOW, f"[? CHECK] \t",
                LIGHT_YELLOW_EX, f"{platform:15} ",
                LIGHT_BLUE_EX, url,
                DIM, f" (Manual check needed)"
            )
    
    print()
    colorPrint(YELLOW, "=" * 120)
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[SUMMARY] \t",
        LIGHT_GREEN_EX, f"Found {found_count} potential matches across platforms"
    )
    colorPrint(YELLOW, "=" * 120, "\n")


def search_with_sherlock_info(username):
    """عرض معلومات عن استخدام Sherlock"""
    print()
    colorPrint(YELLOW, "=" * 120)
    colorPrint(YELLOW, " " * 45, GREEN, "SHERLOCK OSINT TOOL")
    colorPrint(YELLOW, "=" * 120, "\n")
    
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t",
        LIGHT_YELLOW_EX, "Sherlock is a powerful tool to search usernames across 300+ platforms"
    )
    
    print()
    colorPrint(GREEN, "Installation:\n")
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        LIGHT_BLUE_EX, "git clone https://github.com/sherlock-project/sherlock.git"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        LIGHT_BLUE_EX, "cd sherlock"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        LIGHT_BLUE_EX, "python3 -m pip install -r requirements.txt"
    )
    
    print()
    colorPrint(GREEN, "Usage:\n")
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        LIGHT_BLUE_EX, f"python3 sherlock {username}"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        LIGHT_BLUE_EX, f"python3 sherlock {username} --timeout 10"
    )
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        LIGHT_BLUE_EX, f"python3 sherlock {username} --csv"
    )
    
    print()
    colorPrint(YELLOW, "=" * 120, "\n")


def osint_search(username):
    """البحث OSINT الشامل عن اسم المستخدم"""
    print()
    
    # Search across platforms
    search_username_across_platforms(username)
    
    # Show Sherlock info
    search_with_sherlock_info(username)
