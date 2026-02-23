"""
Copyright (c) 2025 obitouka
See the file 'LICENSE' for copying permission
"""

from core.accountDataFetcher import fetch_data 
from core.mediaDownloader import download_media
from core.accountInfoFetcher import fetch_account_info
from core.archiveSearcher import search_archives
from core.osintSearcher import osint_search
from core.bulkDownloader import download_all_media
from core.postAnalyzer import analyze_posts
from core.followerAnalyzer import calculate_engagement_rate
from lib.banner import printBanner
from utils.parser import getArguments

args = getArguments()

if args.name:
    printBanner()
    fetch_data(args.name)
elif args.dload:
    printBanner()
    download_media(args.dload)
elif args.info:
    printBanner()
    export_format = args.export if args.export else None
    fetch_account_info(args.info, export_format)
elif args.archive:
    printBanner()
    search_archives(args.archive)
elif args.osint:
    printBanner()
    osint_search(args.osint)
elif args.bulk:
    printBanner()
    media_type = args.type if args.type else 'all'
    max_count = args.limit if args.limit else None
    download_all_media(args.bulk, media_type, max_count)
elif args.analyze:
    printBanner()
    analyze_posts(args.analyze, export=True)
elif args.engagement:
    printBanner()
    calculate_engagement_rate(args.engagement)