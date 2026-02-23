"""
Copyright (c) 2025 obitouka
See the file 'LICENSE' for copying permission
"""

from curl_cffi import requests
from utils.colorPrinter import *
from datetime import datetime
from core.dataExporter import export_to_json, export_to_csv, prepare_account_data_for_export


def get_time():
    return datetime.now().strftime("%H:%M:%S")


def fetch_account_info(username, export_format=None):
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t\b", 
        LIGHT_YELLOW_EX, "Fetching account information..."
    )
    
    try:
        url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}"
        headers = {
            "X-IG-App-ID": "936619743392459",
        }
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            error_handler(response)
            return 

        user_data = response.json()["data"]["user"]
        display_account_info(user_data)
        
        # Export if requested
        if export_format:
            export_data = prepare_account_data_for_export(user_data)
            if export_format.lower() == 'json':
                export_to_json(export_data, username, "info")
            elif export_format.lower() == 'csv':
                export_to_csv(export_data, username, "info")
            elif export_format.lower() == 'both':
                export_to_json(export_data, username, "info")
                export_to_csv(export_data, username, "info")
        
    except Exception as e:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, f"[ERROR] \t",
            RED, "Failed to fetch account information"
        )


def error_handler(response):
    if response.status_code == 404:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, "[404] \t\t\b",
            RED, "[ERROR] \t\t",
            RED, "User not found"
        )
    elif response.status_code == 429:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, "[429] \t\t\b",
            YELLOW, "[WARNING] \t",
            RED, "Instagram added rate limit to your IP. Try again later"
        )
    else:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, f"[{response.status_code}] \t\t\b",
            RED, "[ERROR] \t\t",
            RED, "Something went wrong"
        )


def display_account_info(user_data):
    print()
    colorPrint(YELLOW, "=" * 120)
    colorPrint(YELLOW, " " * 50, GREEN, "ACCOUNT INFORMATION")
    colorPrint(YELLOW, "=" * 120, "\n")
    
    # Username
    username = user_data.get("username", "N/A")
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[USERNAME] \t",
        LIGHT_BLUE_EX, f"@{username}"
    )
    
    # Full Name
    full_name = user_data.get("full_name", "N/A")
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[FULL NAME] \t",
        LIGHT_BLUE_EX, full_name
    )
    
    # Biography
    biography = user_data.get("biography", "N/A")
    if biography:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[BIO] \t\t",
            LIGHT_BLUE_EX, biography
        )
    
    # Account Type
    is_private = user_data.get("is_private", False)
    is_verified = user_data.get("is_verified", False)
    is_business = user_data.get("is_business_account", False)
    
    account_type = "Private" if is_private else "Public"
    if is_verified:
        account_type += " (Verified ✓)"
    if is_business:
        account_type += " [Business]"
    
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[TYPE] \t\t",
        RED if is_private else LIGHT_GREEN_EX, account_type
    )
    
    # Followers & Following
    followers = user_data.get("edge_followed_by", {}).get("count", 0)
    following = user_data.get("edge_follow", {}).get("count", 0)
    
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[FOLLOWERS] \t",
        LIGHT_BLUE_EX, f"{followers:,}"
    )
    
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[FOLLOWING] \t",
        LIGHT_BLUE_EX, f"{following:,}"
    )
    
    # Posts Count
    posts_count = user_data.get("edge_owner_to_timeline_media", {}).get("count", 0)
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[POSTS] \t",
        LIGHT_BLUE_EX, f"{posts_count:,}"
    )
    
    # External URL
    external_url = user_data.get("external_url", None)
    if external_url:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[WEBSITE] \t",
            LIGHT_BLUE_EX, external_url
        )
    
    # Profile Picture
    profile_pic_url = user_data.get("profile_pic_url_hd", "N/A")
    if profile_pic_url != "N/A":
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[PROFILE PIC] \t",
            LIGHT_BLUE_EX, profile_pic_url
        )
    
    # User ID
    user_id = user_data.get("id", "N/A")
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[USER ID] \t",
        LIGHT_BLUE_EX, user_id
    )
    
    # Category (for business accounts)
    category = user_data.get("category_name", None)
    if category:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[CATEGORY] \t",
            LIGHT_BLUE_EX, category
        )
    
    print()
    colorPrint(YELLOW, "=" * 120, "\n")
