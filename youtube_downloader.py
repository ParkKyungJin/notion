import yt_dlp
import json

def get_video_info(url):
    """Fetches video information and available formats."""
    ydl_opts = {'quiet': True, 'skip_download': True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
            return info
        except yt_dlp.utils.DownloadError as e:
            print(f"오류: {e}")
            return None

def download_video(url, format_id, title):
    """Downloads a video with the selected format."""
    # Sanitize filename
    safe_title = "".join([c for c in title if c.isalpha() or c.isdigit() or c==' ']).rstrip()

    ydl_opts = {
        'format': format_id,
        'outtmpl': f'{safe_title}.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"'{title}' 다운로드를 시작합니다...")
        ydl.download([url])
        print("다운로드 완료!")

def download_mp3(url, title):
    """Downloads and converts the video to MP3."""
    # Sanitize filename
    safe_title = "".join([c for c in title if c.isalpha() or c.isdigit()or c==' ']).rstrip()

    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': f'{safe_title}.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"'{title}'의 MP3 다운로드를 시작합니다...")
        ydl.download([url])
        print("MP3 다운로드 및 변환 완료!")

def main():
    """Main function to run the downloader."""
    url = input("유튜브 영상 URL을 입력하세요: ")
    info = get_video_info(url)

    if not info:
        return

    title = info.get('title', 'video')
    print(f"\n영상 제목: {title}")

    print("\n원하는 작업을 선택하세요:")
    print("1. 동영상 다운로드")
    print("2. MP3 다운로드")
    choice = input("선택 (1 또는 2): ")

    if choice == '1':
        formats = info.get('formats', [])
        print("\n사용 가능한 동영상 포맷 (비디오+오디오):")
        video_formats = []
        for f in formats:
            # Filter for formats that have both video and audio
            if f.get('vcodec') != 'none' and f.get('acodec') != 'none':
                video_formats.append(f)
                print(f"  ID: {f['format_id']}, 해상도: {f.get('resolution', 'N/A')}, 확장자: {f['ext']}")

        if not video_formats:
            print("결합된 비디오/오디오 스트림을 찾을 수 없습니다. 다른 영상을 시도해 주세요.")
            return

        format_choice = input("다운로드할 포맷의 ID를 입력하세요: ")
        download_video(url, format_choice, title)

    elif choice == '2':
        download_mp3(url, title)
    else:
        print("잘못된 선택입니다. 1 또는 2를 입력하세요.")

if __name__ == "__main__":
    main()
