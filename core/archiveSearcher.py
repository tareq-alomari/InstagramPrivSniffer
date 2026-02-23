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


def search_wayback_machine(username):
    """البحث في Wayback Machine عن نسخ محفوظة من الحساب"""
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t", 
        LIGHT_YELLOW_EX, "Searching Wayback Machine archives..."
    )
    
    try:
        url = f"https://web.archive.org/cdx/search/cdx?url=instagram.com/{username}&output=json&limit=100"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if len(data) > 1:  # First row is headers
                colorPrint(
                    CYAN, f"[{get_time()}] \t",
                    GREEN, "[SUCCESS] \t",
                    LIGHT_GREEN_EX, f"Found {len(data)-1} archived snapshots"
                )
                display_wayback_results(data[1:], username)  # Skip header row
            else:
                colorPrint(
                    CYAN, f"[{get_time()}] \t",
                    YELLOW, "[INFO] \t\t",
                    LIGHT_YELLOW_EX, "No archived snapshots found"
                )
        else:
            colorPrint(
                CYAN, f"[{get_time()}] \t",
                RED, "[ERROR] \t",
                RED, f"Failed to search archives (Status: {response.status_code})"
            )
    except Exception as e:
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            RED, "[ERROR] \t",
            RED, f"Error searching Wayback Machine: {str(e)}"
        )


def display_wayback_results(snapshots, username):
    """عرض نتائج Wayback Machine"""
    print()
    colorPrint(YELLOW, "=" * 120)
    colorPrint(YELLOW, " " * 45, GREEN, "WAYBACK MACHINE ARCHIVES")
    colorPrint(YELLOW, "=" * 120, "\n")
    
    # Group by year
    years = {}
    for snapshot in snapshots:
        timestamp = snapshot[1]
        year = timestamp[:4]
        if year not in years:
            years[year] = []
        years[year].append(snapshot)
    
    # Display grouped results
    for year in sorted(years.keys(), reverse=True):
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, f"[YEAR {year}] \t",
            LIGHT_BLUE_EX, f"{len(years[year])} snapshots"
        )
    
    print()
    
    # Show first 5 snapshots with links
    colorPrint(GREEN, "Latest 5 archived snapshots:\n")
    for i, snapshot in enumerate(snapshots[:5], 1):
        timestamp = snapshot[1]
        year = timestamp[:4]
        month = timestamp[4:6]
        day = timestamp[6:8]
        
        archive_url = f"https://web.archive.org/web/{timestamp}/https://www.instagram.com/{username}/"
        
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, f"[{i}] \t\t",
            LIGHT_YELLOW_EX, f"{year}-{month}-{day} ",
            LIGHT_BLUE_EX, archive_url
        )
    
    print()
    colorPrint(YELLOW, "=" * 120, "\n")


def search_google_cache(username):
    """البحث في Google عن نتائج مرتبطة بالحساب"""
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t", 
        LIGHT_YELLOW_EX, "Generating Google search queries..."
    )
    
    print()
    colorPrint(YELLOW, "=" * 120)
    colorPrint(YELLOW, " " * 45, GREEN, "GOOGLE SEARCH QUERIES")
    colorPrint(YELLOW, "=" * 120, "\n")
    
    queries = [
        f"site:instagram.com/{username}",
        f"site:instagram.com \"{username}\"",
        f"\"{username}\" instagram",
        f"cache:instagram.com/{username}",
        f"site:instagram.com/{username} inurl:p",
        f"site:instagram.com/{username} inurl:reel"
    ]
    
    for i, query in enumerate(queries, 1):
        google_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, f"[QUERY {i}] \t",
            LIGHT_YELLOW_EX, query
        )
        colorPrint(
            CYAN, f"[{get_time()}] \t",
            GREEN, "[LINK] \t\t",
            LIGHT_BLUE_EX, google_url, "\n"
        )
    
    colorPrint(YELLOW, "=" * 120, "\n")
    
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[TIP] \t\t",
        LIGHT_YELLOW_EX, "Open these links in your browser to search manually"
    )
    print()


def search_archives(username):
    """البحث في الأرشيفات المختلفة"""
    print()
    colorPrint(
        CYAN, f"[{get_time()}] \t",
        GREEN, "[INFO] \t\t", 
        LIGHT_YELLOW_EX, f"Searching archives for: @{username}"
    )
    print()
    
    # Search Wayback Machine
    search_wayback_machine(username)
    
    # Generate Google search queries
    search_google_cache(username)
