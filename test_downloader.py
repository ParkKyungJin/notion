import os
import yt_dlp
from youtube_downloader import download_mp3, download_video, get_video_info

TEST_URL = "https://www.youtube.com/watch?v=aqz-KE-bpKQ" # Big Buck Bunny

def test_downloader():
    print("--- Running Downloader Tests ---")

    info = get_video_info(TEST_URL)
    if not info:
        print("FAILURE: Could not retrieve video info. Aborting tests.")
        return

    title = info.get('title', 'video')
    # Sanitize filename for verification
    safe_title = "".join([c for c in title if c.isalpha() or c.isdigit() or c==' ']).rstrip()

    # --- Test MP3 Download ---
    print("\n--- Testing MP3 Download ---")
    try:
        download_mp3(TEST_URL, title)
        expected_filename = f"{safe_title}.mp3"
        if os.path.exists(expected_filename):
            print(f"SUCCESS: MP3 file '{expected_filename}' created.")
            os.remove(expected_filename)
            print(f"Cleaned up '{expected_filename}'.")
        else:
            print(f"FAILURE: MP3 file '{expected_filename}' was not created.")
    except Exception as e:
        print(f"An error occurred during MP3 test: {e}")

    # --- Test Video Download ---
    print("\n--- Testing Video Download ---")
    try:
        # Find a low-resolution format for a quick test
        formats = info.get('formats', [])
        test_format = None
        for f in formats:
            if f.get('vcodec') != 'none' and f.get('acodec') != 'none' and f.get('height', 0) <= 360:
                test_format = f
                break

        if not test_format:
            print("SKIPPING: Could not find a suitable low-res video format for testing.")
            return

        format_id = test_format['format_id']
        ext = test_format['ext']
        print(f"Testing with format ID: {format_id} ({test_format.get('resolution')})")

        download_video(TEST_URL, format_id, title)

        expected_filename = f"{safe_title}.{ext}"
        if os.path.exists(expected_filename):
            print(f"SUCCESS: Video file '{expected_filename}' created.")
            os.remove(expected_filename)
            print(f"Cleaned up '{expected_filename}'.")
        else:
            print(f"FAILURE: Video file '{expected_filename}' was not created.")

    except Exception as e:
        print(f"An error occurred during Video test: {e}")


if __name__ == "__main__":
    test_downloader()
