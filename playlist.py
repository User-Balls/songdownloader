import yt_dlp as youtube_dl

video_url = 0

def convert_to_mp3(url):
    try:
        video_info = youtube_dl.YoutubeDL().extract_info(url=url, download=False)
        filename = f"downloads/{video_info['title']}.mp3"

        options = {
            'format': 'bestaudio/best',
            'keepvideo': False,
            'outtmpl': filename,
        }

        with youtube_dl.YoutubeDL(options) as ydl:
            ydl.download([video_info['webpage_url']])

        print(f"Download complete: {filename}")
    except Exception as e:
        print(f"Error downloading {url}: {e}")

def download_playlist(playlist_url):
    ydl_opts = {
        'extract_flat': True,
        'skip_download': True,
    }

    with youtube_dl.YoutubeDL(ydl_opts) as ydl:
        playlist_info = ydl.extract_info(playlist_url, download=False)
        for video in playlist_info['entries']:
            video_url = video['url']
            convert_to_mp3(video_url)

# Example usage:
playlist_url = input("Enter the URL of the YouTube playlist: ")
download_playlist(playlist_url)