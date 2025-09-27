import ffmpeg
import yt_dlp as youtube_dl
video_url = 0
def convert_to_mp3(url):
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

# Example usage:
while video_url != " ":
    video_url = input("Enter the URL of the YouTube video: ")
    if video_url == " ":
        break
    else:
        convert_to_mp3(video_url)