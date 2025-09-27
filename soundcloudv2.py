import yt_dlp
import os
from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3, APIC
import requests


def sanitize_filename(name):
    return "".join(c if c.isalnum() or c in " ._-()" else "_" for c in name)


def embed_metadata(file_path, metadata):
    try:
        audio = EasyID3(file_path)
    except Exception:
        audio = EasyID3(file_path)
    
    audio["title"] = metadata.get("title", "Unknown Title")
    audio["artist"] = metadata.get("uploader", "Unknown Artist")
    audio["album"] = metadata.get("album", "SoundCloud")
    if "genre" in metadata:
        audio["genre"] = metadata["genre"]
    audio.save()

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
    print(f"🎵 Fetching info from: {url}")

    ydl_opts = {
        'quiet': True,
        'extract_flat': False,
        'dump_single_json': True,
        'force_generic_extractor': False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    entries = info.get('entries', [info])  # Playlist or single video

    print(f"🔎 Found {len(entries)} item(s). Starting download...\n")

    for entry in entries:
        print(f"🎶 Downloading: {entry['title']} by {entry.get('uploader', 'Unknown')}")
        ydl_opts = {
            'format': 'bestaudio/best',
            'quiet': False,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '320',
            }],
            'postprocessor_args': ['-b:a', '320k'],
            'outtmpl': 'temp_audio.%(ext)s',
            'noplaylist': True  # Already handled manually
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([entry['webpage_url']])

        title = entry.get('title', 'Unknown Title')
        artist = entry.get('uploader', 'Unknown Artist')
        final_name = sanitize_filename(f"{artist} - {title}.mp3")

        if os.path.exists("temp_audio.mp3"):
            os.rename("temp_audio.mp3", final_name)
            embed_metadata(final_name, entry)
            print(f"✅ Saved: {final_name}")
            print(f"📁 Location: {os.path.abspath(final_name)}\n")
        else:
            print(f"⚠️ Could not find output for: {title}")


def main():
    url = input("Enter YouTube/SoundCloud link (single or playlist): ").strip()
    download_audio_high_quality(url)


if __name__ == "__main__":
    main()