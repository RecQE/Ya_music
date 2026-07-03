from pytubefix import YouTube
from pytubefix import Playlist
import yt_dlp
import os

url = 'https://youtube.com/playlist?list=PLTP0O98oD41Q2WGOQ3LPOQ6_4KBnzHOS2&si=33w9blFjuR3xWRdr'

ydl_opts = {
    'extract_flat': True,
    'playlist_items': '1-infinite',
     'cookiefile': 'cookies.txt', # Раскомментируй, если список длинный или приватный
    'quiet': True,
}

vid = []

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    try:
        result = ydl.extract_info(url, download=False)
        if 'entries' in result:
            videos = list(result['entries'])
            print(f"Найдено видео: {len(videos)}")
            for i, video in enumerate(videos, 1):
                if (f"{video.get('title')}" != 'None' and f"{video.get('title')}" != '[Deleted video]' and f"{video.get('title')}" != '[Private video]'):
                    print(f"{i}. {video.get('title')}", end="    ")
                    print( str(int(video.get('duration')//60)) + ':' + str(int(video.get('duration')%60)) )
                    ans = input()
                    if(ans=='э'):
                        vid += [video.get('url')]
                    if(ans=='break'):
                        break
                    #print(vid)

    except Exception as e:
        print(f"Ошибка: {e}")


ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': '%(title)s.%(ext)s',
    'quite': True
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    for url in vid:
        try:
            ydl.download([url])
        except Exception as e:
            print(f"Ошибка: {e}")



