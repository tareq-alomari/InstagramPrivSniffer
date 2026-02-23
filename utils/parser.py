"""
Copyright (c) 2025 obitouka
See the file 'LICENSE' for copying permission 
"""

from argparse import ArgumentParser
from lib.version import __version__

def getArguments(): 
    parser = ArgumentParser(
            prog='InstagramPrivSniffer ',
            description="What my tool does: ",
            epilog='Thanks for using my tool!'
        )

    parser.add_argument(
        "-n", "--name", 
        metavar="USERNAME",
        help="Enter username to fetch collaborated posts even from private accounts", 
        type=str
    )

    parser.add_argument(
        "-d", "--dload",
        metavar="POSTURL",
        help="Enter post URL to download media", 
        type=str
    )

    parser.add_argument(
        "-i", "--info",
        metavar="USERNAME",
        help="Fetch detailed account information", 
        type=str
    )

    parser.add_argument(
        "-e", "--export",
        metavar="FORMAT",
        choices=['json', 'csv', 'both'],
        help="Export data format: json, csv, or both (use with -i)", 
        type=str
    )

    parser.add_argument(
        "-a", "--archive",
        metavar="USERNAME",
        help="Search for archived snapshots (Wayback Machine & Google)", 
        type=str
    )

    parser.add_argument(
        "-o", "--osint",
        metavar="USERNAME",
        help="Search username across multiple platforms (OSINT)", 
        type=str
    )

    parser.add_argument(
        "-b", "--bulk",
        metavar="USERNAME",
        help="Download all media from account (images/videos)", 
        type=str
    )

    parser.add_argument(
        "--analyze",
        metavar="USERNAME",
        help="Analyze posts (hashtags, mentions, engagement, best times)", 
        type=str
    )

    parser.add_argument(
        "--engagement",
        metavar="USERNAME",
        help="Calculate engagement rate", 
        type=str
    )

    parser.add_argument(
        "-t", "--type",
        metavar="TYPE",
        choices=['all', 'images', 'videos'],
        default='all',
        help="Media type to download: all, images, or videos (use with -b)", 
        type=str
    )

    parser.add_argument(
        "-l", "--limit",
        metavar="COUNT",
        help="Limit number of media to download (use with -b)", 
        type=int
    )

    parser.add_argument(
        "--version", 
        help="version of this tool", 
        action="version", 
        version=f"InstagramPrviSniffer {__version__}"
    )

    return parser.parse_args()