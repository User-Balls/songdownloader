import yt_dlp
import os
from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3, APIC, error
import requests
import os



def sanitize_filename(name):
    return "".join(c if c.isalnum() or c in " ._-()" else "_" for c in name)

def embed_metadata(file_path, metadata):
    try:
        audio = EasyID3(file_path)
    except error:
        audio = EasyID3()

    audio["title"] = metadata.get("title", "Unknown Title")
    audio["artist"] = metadata.get("uploader", "Unknown Artist")
    audio["album"] = metadata.get("album", "SoundCloud")
    if "genre" in metadata:
        audio["genre"] = metadata["genre"]
    audio.save(file_path)

    # Optional: Add thumbnail/cover art if available
    if "thumbnail" in metadata:
        try:
            img_data = requests.get(metadata["thumbnail"]).content
            audio = ID3(file_path)
            audio.add(
                APIC(
                    encoding=3,
                    mime="image/jpeg",
                    type=3,
                    desc="Cover",
                    data=img_data,
                )
            )
            audio.save()
        except Exception as e:
            print("⚠️ Could not embed thumbnail:", e)

def download_audio_high_quality(url):
    print(f"🎵 Downloading from: {url}")

    metadata = {}

    def hook(d):
        if d['status'] == 'finished':
            metadata.update(d.get('info_dict', {}))

    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': False,
        'progress_hooks': [hook],
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
        'postprocessor_args': ['-b:a', '320k'],
        'outtmpl': 'temp_audio.%(ext)s',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    title = metadata.get('title', 'Unknown Title')
    artist = metadata.get('uploader', 'Unknown Artist')
    final_name = sanitize_filename(f"{artist} - {title}.mp3")

    if os.path.exists("temp_audio.mp3"):
        os.rename("temp_audio.mp3", final_name)
        embed_metadata(final_name, metadata)
        print(f"✅ Saved as: {final_name} with embedded metadata.")
        print(f"🔗 Full path: {os.path.abspath(final_name)}")
    else:
        print("⚠️ Could not find downloaded file to rename.")

def main():
    url = input("Enter SoundCloud or music URL: ").strip()
    download_audio_high_quality(url)

if __name__ == "__main__":
    main()