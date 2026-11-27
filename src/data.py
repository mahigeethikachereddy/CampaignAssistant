from __future__ import annotations

import pandas as pd


SAMPLE_CAMPAIGNS = pd.DataFrame([
    ["Instagram", "Reel", "skincare", "Evening", 12800, 1120, 84, 143, 391],
    ["Instagram", "Carousel", "skincare", "Afternoon", 9100, 580, 62, 75, 220],
    ["TikTok", "Short video", "student life", "Evening", 18500, 1680, 122, 214, 487],
    ["Instagram", "Story", "product launch", "Morning", 7600, 302, 23, 38, 185],
    ["TikTok", "Short video", "skincare", "Afternoon", 22000, 1940, 171, 256, 613],
    ["Instagram", "Reel", "student life", "Evening", 15300, 1410, 103, 187, 442],
    ["YouTube", "Short video", "creator tips", "Evening", 13400, 970, 76, 105, 532],
    ["Instagram", "Carousel", "creator tips", "Morning", 8300, 495, 51, 66, 294],
    ["TikTok", "Short video", "product launch", "Evening", 24500, 2030, 189, 292, 721],
    ["Instagram", "Story", "student life", "Afternoon", 6700, 297, 34, 29, 173],
    ["YouTube", "Short video", "skincare", "Afternoon", 16200, 1195, 97, 131, 648],
    ["Instagram", "Reel", "creator tips", "Evening", 14100, 1320, 118, 164, 501],
    ["TikTok", "Short video", "student life", "Morning", 17700, 1485, 134, 176, 438],
    ["Instagram", "Carousel", "product launch", "Evening", 10500, 735, 81, 92, 354],
    ["YouTube", "Short video", "student life", "Afternoon", 15100, 1130, 91, 119, 526],
    ["Instagram", "Reel", "product launch", "Afternoon", 11900, 1012, 75, 130, 382],
    ["TikTok", "Short video", "creator tips", "Evening", 21300, 1950, 162, 238, 744],
    ["Instagram", "Story", "skincare", "Morning", 7200, 311, 29, 31, 206],
    ["YouTube", "Short video", "product launch", "Evening", 17200, 1370, 110, 153, 692],
    ["Instagram", "Carousel", "student life", "Afternoon", 9400, 655, 72, 88, 301],
    ["TikTok", "Short video", "skincare", "Evening", 23100, 2100, 176, 283, 682],
    ["Instagram", "Reel", "student life", "Morning", 13600, 1135, 88, 142, 397],
    ["YouTube", "Short video", "creator tips", "Afternoon", 14700, 1080, 99, 126, 573],
    ["Instagram", "Carousel", "skincare", "Evening", 9900, 761, 64, 101, 316],
], columns=["platform", "format", "topic", "post_time", "impressions", "likes", "comments", "shares", "clicks"])
