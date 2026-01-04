import streamlit as st
import yt_dlp
import os
import subprocess
import shutil
from pathlib import Path

# Configuration
DOWNLOAD_DIR = "downloads"
MAX_FILE_SIZE_WARNING_MB = 200

# Page configuration
st.set_page_config(
    page_title="YouTube Downloader",
    page_icon="🎬",
    layout="centered"
)

def check_ffmpeg():
    """Verify FFmpeg installation and availability."""
    try:
        result = subprocess.run(
            ['ffmpeg', '-version'],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.returncode == 0
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False

def convert_to_web_compatible(input_file, output_file):
    """Convert video to browser-compatible MP4 format."""
    ffmpeg_cmd = [
        'ffmpeg', '-i', input_file,
        '-c:v', 'libx264',
        '-profile:v', 'baseline',
        '-level', '3.0',
        '-pix_fmt', 'yuv420p',
        '-crf', '23',
        '-c:a', 'aac',
        '-b:a', '128k',
        '-movflags', '+faststart',
        '-max_muxing_queue_size', '1024',
        '-y',
        output_file
    ]
    
    result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)
    return result.returncode == 0, result.stderr

def download_video(url):
    """Download video from YouTube URL."""
    Path(DOWNLOAD_DIR).mkdir(exist_ok=True)
    
    ydl_opts = {
        'format': 'best[ext=mp4]/bestvideo[ext=mp4]+bestaudio/best',
        'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
        'quiet': True,
        'no_warnings': True,
        'merge_output_format': 'mp4',
        'extractor_args': {'youtube': {'player_client': ['android']}},
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_title = info.get('title', 'video')
        video_file = ydl.prepare_filename(info)
    
    return video_file, video_title

def cleanup_downloads():
    """Remove all downloaded files."""
    if os.path.exists(DOWNLOAD_DIR):
        shutil.rmtree(DOWNLOAD_DIR)
        Path(DOWNLOAD_DIR).mkdir(exist_ok=True)

# Main UI
st.title("YouTube Video Downloader")
st.markdown("Download and convert YouTube videos to MP4 format")

# Check FFmpeg availability
if not check_ffmpeg():
    st.error("FFmpeg is not installed or not found in system PATH")
    with st.expander("Installation Instructions"):
        st.markdown("""
        **Windows (PowerShell as Administrator):**
        ```
        winget install Gyan.FFmpeg
        ```
        
        **macOS:**
        ```
        brew install ffmpeg
        ```
        
        **Linux (Ubuntu/Debian):**
        ```
        sudo apt update && sudo apt install ffmpeg
        ```
        
        After installation, restart the application.
        """)
    st.stop()

# Input section
col1, col2 = st.columns([4, 1])

with col1:
    url = st.text_input(
        "YouTube URL",
        placeholder="https://www.youtube.com/watch?v=...",
        label_visibility="collapsed"
    )

with col2:
    download_button = st.button("Download", type="primary", use_container_width=True)

# Download process
if download_button:
    if not url or not ("youtube.com" in url or "youtu.be" in url):
        st.error("Please enter a valid YouTube URL")
    else:
        try:
            # Download phase
            with st.spinner("Downloading video..."):
                video_file, video_title = download_video(url)
            
            st.success(f"Downloaded: {os.path.basename(video_file)}")
            
            # Conversion phase
            output_file = os.path.join(DOWNLOAD_DIR, f"{video_title}_converted.mp4")
            
            with st.spinner("Converting to web-compatible format..."):
                success, error_msg = convert_to_web_compatible(video_file, output_file)
            
            if not success:
                st.warning("Conversion failed. Using original file.")
                if st.checkbox("Show error details"):
                    st.code(error_msg[-500:] if len(error_msg) > 500 else error_msg)
                final_file = video_file
            else:
                final_file = output_file
            
            # File information
            file_size_mb = os.path.getsize(final_file) / (1024 * 1024)
            
            col_info1, col_info2 = st.columns(2)
            with col_info1:
                st.metric("File Size", f"{file_size_mb:.1f} MB")
            with col_info2:
                st.metric("Format", "MP4")
            
            if file_size_mb > MAX_FILE_SIZE_WARNING_MB:
                st.warning(f"Large file size ({file_size_mb:.1f} MB) may cause playback issues in browser")
            
            # Read file data
            with open(final_file, "rb") as file:
                video_data = file.read()
            
            # Video preview
            st.subheader("Preview")
            try:
                st.video(video_data, format="video/mp4")
            except Exception as e:
                st.info("Preview unavailable. Use the download button below.")
                if st.checkbox("Show preview error"):
                    st.code(str(e))
            
            # Download button
            st.download_button(
                label="Download Video",
                data=video_data,
                file_name=f"{video_title}.mp4",
                mime="video/mp4",
                use_container_width=True,
            )
            
            # Cleanup option
            with st.expander("Manage Downloads"):
                st.caption(f"Storage location: {os.path.abspath(DOWNLOAD_DIR)}")
                if st.button("Clear All Downloads", type="secondary"):
                    try:
                        cleanup_downloads()
                        st.success("Download folder cleared")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Cleanup error: {str(e)}")
        
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
            
            with st.expander("Troubleshooting"):
                st.code(str(e))
                st.markdown("""
                **Common solutions:**
                - Verify FFmpeg is installed and in system PATH
                - Check your internet connection
                - Try a different video URL
                - Disable VPN if active
                - Restart the application
                """)

# Footer
st.divider()
st.caption("Note: This tool is for personal use only. Respect copyright laws and YouTube's terms of service.")