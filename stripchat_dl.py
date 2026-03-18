#!/usr/bin/env python3
"""
============================================================
  Stripchat Video Downloader  —  v2.0
  Open-source | Windows AMD64 | CMD Tool
============================================================
"""

import subprocess, sys, os, re, shutil, tempfile, json

# ── ANSI colours ───────────────────────────────────────────────────────────
R   = "\033[91m"; G = "\033[92m"; Y = "\033[93m"
B   = "\033[94m"; C = "\033[96m"; W = "\033[97m"
DIM = "\033[2m";  RST = "\033[0m"

BANNER = f"""
{C}╔══════════════════════════════════════════════════════╗
║        Stripchat Video Downloader  v2.0              ║
╚══════════════════════════════════════════════════════╝{RST}
"""

# ──────────────────────────────────────────────────────────────────────────
#  Helpers
# ──────────────────────────────────────────────────────────────────────────

def enable_ansi():
    if sys.platform == "win32":
        try:
            import ctypes
            k = ctypes.windll.kernel32
            k.SetConsoleMode(k.GetStdHandle(-11), 7)
        except Exception:
            pass

def check_dep(name):
    return shutil.which(name) is not None

def prompt(label, default="", required=True):
    suffix = f" [{default}]" if default else ""
    while True:
        val = input(f"{B}  >{RST} {label}{suffix}: ").strip()
        if val:      return val
        if default:  return default
        if not required: return ""
        print(f"{Y}  [!] Required — please enter a value.{RST}")

def prompt_yn(label, default=False):
    hint = "Y/n" if default else "y/N"
    val  = input(f"{B}  >{RST} {label} ({hint}): ").strip().lower()
    if not val: return default
    return val in ("y", "yes")

def parse_time(raw):
    raw = raw.strip()
    if re.match(r"^\d+(\.\d+)?$", raw): return raw
    if re.match(r"^\d{1,2}:\d{2}(:\d{2})?$", raw): return raw
    raise ValueError(f"Unrecognised time format: '{raw}'")

def cookies_to_file(cookie_str):
    """Convert raw Cookie: header string → Netscape cookies.txt temp file."""
    lines = ["# Netscape HTTP Cookie File\n"]
    for pair in cookie_str.split(";"):
        pair = pair.strip()
        if "=" not in pair:
            continue
        name, _, value = pair.partition("=")
        lines.append(
            f".stripchat.com\tTRUE\t/\tTRUE\t2147483647\t"
            f"{name.strip()}\t{value.strip()}\n"
        )
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".txt",
                                     delete=False, encoding="utf-8")
    tmp.writelines(lines)
    tmp.close()
    return tmp.name

# ──────────────────────────────────────────────────────────────────────────
#  Step A — list videos from a collection page
# ──────────────────────────────────────────────────────────────────────────

def list_collection(collection_url, cookie_args, ua):
    """
    Run yt-dlp --flat-playlist on the collection page and return
    a list of dicts: [{id, title, url}, ...]
    """
    cmd = [
        "yt-dlp",
        "--flat-playlist",
        "--dump-single-json",
        "--user-agent", ua,
        "--no-warnings",
    ] + cookie_args + [collection_url]

    print(f"\n{C}  Fetching video list from collection page …{RST}")
    print(f"{DIM}  (this may take 10–30 seconds){RST}\n")

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return None, "Timed out while fetching the collection page."

    if result.returncode != 0:
        return None, result.stderr.strip()

    try:
        data    = json.loads(result.stdout)
        entries = data.get("entries", [])
        videos  = []
        for e in entries:
            if not e:
                continue
            vid_url = e.get("url") or e.get("webpage_url") or ""
            # Make sure it's a full URL
            if vid_url and not vid_url.startswith("http"):
                vid_url = "https://stripchat.com" + vid_url
            videos.append({
                "id":    e.get("id", "?"),
                "title": e.get("title") or e.get("id") or "Untitled",
                "url":   vid_url,
            })
        return videos, None
    except (json.JSONDecodeError, KeyError) as ex:
        return None, f"Could not parse yt-dlp output: {ex}"


def pick_videos(videos):
    """Display numbered list and let user select one or more."""
    print(f"\n{W}  Found {len(videos)} video(s) in this collection:{RST}\n")
    for i, v in enumerate(videos, 1):
        title = v["title"][:70] + ("…" if len(v["title"]) > 70 else "")
        print(f"  {B}{i:>3}{RST}  {title}")

    print(f"""
{DIM}  Examples of valid input:
       3          → download video #3
       1,4,7      → download videos 1, 4 and 7
       2-5        → download videos 2 through 5
       all        → download every video{RST}
""")
    while True:
        raw = prompt("Enter video number(s) to download").strip().lower()
        try:
            if raw == "all":
                return list(range(len(videos)))

            indices = set()
            for part in raw.split(","):
                part = part.strip()
                if "-" in part:
                    a, b = part.split("-", 1)
                    indices.update(range(int(a) - 1, int(b)))
                else:
                    indices.add(int(part) - 1)

            valid = [i for i in sorted(indices) if 0 <= i < len(videos)]
            if not valid:
                print(f"{Y}  [!] No valid numbers — try again.{RST}")
                continue

            print(f"\n{G}  Selected:{RST}")
            for i in valid:
                print(f"    • {videos[i]['title']}")
            if prompt_yn("\n  Confirm?", default=True):
                return valid
        except (ValueError, TypeError):
            print(f"{Y}  [!] Could not understand that — try again.{RST}")

# ──────────────────────────────────────────────────────────────────────────
#  Step B — manual stream URL fallback
# ──────────────────────────────────────────────────────────────────────────

def guide_manual_url():
    print(f"""
{Y}╔══════════════════════════════════════════════════════════════╗
║   HOW TO GET THE DIRECT VIDEO STREAM URL FROM YOUR BROWSER  ║
╚══════════════════════════════════════════════════════════════╝{RST}

{W}  1.{RST} Open Chrome or Edge and go to your collection page.
{W}  2.{RST} Press {C}F12{RST} to open DevTools.
{W}  3.{RST} Click the {C}Network{RST} tab at the top of DevTools.
{W}  4.{RST} In the filter box, type:  {C}m3u8{RST}
         (this filters for video stream requests)
{W}  5.{RST} Now {C}click the video{RST} you want to play.
{W}  6.{RST} A few items will appear in the Network list.
         Look for one that ends in {C}.m3u8{RST}  or contains  {C}/playlist{RST}
{W}  7.{RST} Right-click it → {C}Copy{RST} → {C}Copy URL{RST}
{W}  8.{RST} Paste that URL below.

{DIM}  The URL will look something like:
  https://hls-pull.stripchat.com/hls/stream_xxxxx/playlist.m3u8
  or
  https://edge-vod.stripchat.com/recorded/xxxxx/master.m3u8{RST}
""")
    return prompt("Paste the direct stream / m3u8 URL here")

# ──────────────────────────────────────────────────────────────────────────
#  Download engine
# ──────────────────────────────────────────────────────────────────────────

def download_video(url, cookie_args, ua, out_dir, section_args):
    output_tmpl = os.path.join(out_dir, "%(title)s.%(ext)s")
    cmd = [
        "yt-dlp",
        "--user-agent",          ua,
        "-f",                    "bestvideo+bestaudio/best",
        "--merge-output-format", "mp4",
        "-o",                    output_tmpl,
        "--no-playlist",
        "--progress",
    ] + cookie_args + section_args + [url]

    print(f"\n{C}  Downloading …{RST}\n")
    try:
        subprocess.run(cmd, check=True)
        print(f"\n{G}  ✔  Saved to: {out_dir}{RST}\n")
        return True
    except subprocess.CalledProcessError:
        print(f"\n{R}  ✘  Download failed for: {url}{RST}\n")
        return False

# ──────────────────────────────────────────────────────────────────────────
#  Main
# ──────────────────────────────────────────────────────────────────────────

def main():
    enable_ansi()
    print(BANNER)

    # 0. Dependency check
    missing = [t for t in ("yt-dlp", "ffmpeg") if not check_dep(t)]
    if missing:
        print(f"{R}  [ERROR] Missing: {', '.join(missing)}{RST}")
        print(f"{Y}  Run install.bat first, then try again.{RST}")
        input("\nPress Enter to exit...")
        sys.exit(1)
    print(f"{G}  [OK] yt-dlp and ffmpeg found.{RST}\n")

    # ── 1. Cookie authentication ───────────────────────────────────────────
    print(f"{W}─── Step 1 of 4 · Authentication ────────────────────────────{RST}")
    print(f"""
  How do you want to provide your session cookies?
  {B}1{RST}  Paste raw cookie string  (from browser DevTools → Network → Cookie header)
  {B}2{RST}  Path to a cookies.txt file  (exported with "Get cookies.txt LOCALLY")
""")
    while True:
        choice = input(f"{B}  >{RST} Enter 1 or 2: ").strip()
        if choice in ("1", "2"):
            break

    tmp_cookie_file = None
    if choice == "1":
        print(f"\n{DIM}  Open DevTools → Network tab → click any request → copy 'Cookie:' header value.{RST}")
        raw_cookies     = prompt("Paste cookie string")
        tmp_cookie_file = cookies_to_file(raw_cookies)
        cookie_args     = ["--cookies", tmp_cookie_file]
    else:
        while True:
            p = prompt("Path to cookies.txt")
            if os.path.isfile(p):
                cookie_args = ["--cookies", p]
                break
            print(f"{R}  [ERROR] File not found: {p}{RST}")

    # User-Agent
    default_ua = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
    print(f"\n{DIM}  Press Enter to use default Chrome User-Agent.{RST}")
    ua = prompt("User-Agent", default=default_ua)

    # ── 2. Video selection method ──────────────────────────────────────────
    print(f"\n{W}─── Step 2 of 4 · Choose How to Pick Your Video ─────────────{RST}")
    print(f"""
  {B}1{RST}  Give me the collection URL  →  I'll list all videos so you can pick
       Example: https://stripchat.com/collection/ModelName/

  {B}2{RST}  I already have the direct stream URL  →  paste it and download immediately
       (use this if Method 1 doesn't list videos)
""")
    while True:
        method = input(f"{B}  >{RST} Enter 1 or 2: ").strip()
        if method in ("1", "2"):
            break

    # ── 3. Output folder ───────────────────────────────────────────────────
    print(f"\n{W}─── Step 3 of 4 · Output Folder ─────────────────────────────{RST}")
    default_out = os.path.join(os.path.expanduser("~"), "Downloads", "Stripchat")
    out_dir     = prompt("Download folder", default=default_out)
    os.makedirs(out_dir, exist_ok=True)

    # ── 4. Partial clip ────────────────────────────────────────────────────
    print(f"\n{W}─── Step 4 of 4 · Clip / Partial Download ───────────────────{RST}")
    section_args = []
    if prompt_yn("Download only a specific part of the video?", default=False):
        print(f"{DIM}  Format: HH:MM:SS  or  MM:SS  or plain seconds{RST}")
        while True:
            try:
                start = parse_time(prompt("Start time (e.g. 00:05:30)"))
                end   = parse_time(prompt("End   time (e.g. 00:15:00)"))
                section_args = [
                    "--download-sections", f"*{start}-{end}",
                    "--force-keyframes-at-cuts",
                ]
                print(f"{G}  [OK] Will clip {start} → {end}{RST}")
                break
            except ValueError as e:
                print(f"{R}  [!] {e}{RST}")

    # ── Execute ────────────────────────────────────────────────────────────
    print(f"\n{C}══════════════════════════════════════════════════════{RST}")

    if method == "1":
        # Auto-list collection
        collection_url = prompt("\n  Paste your collection URL (e.g. https://stripchat.com/collection/ModelName/)")

        videos, error = list_collection(collection_url, cookie_args, ua)

        if error or not videos:
            print(f"{R}  [!] Could not retrieve video list.{RST}")
            if error:
                print(f"{DIM}  Reason: {error}{RST}")
            print(f"""
{Y}  ── Falling back to Manual Mode ──────────────────────────{RST}
  yt-dlp could not read the collection page automatically.
  This happens when the site loads videos via JavaScript.

  We will use the browser Network tab method instead.
""")
            stream_url = guide_manual_url()
            download_video(stream_url, cookie_args, ua, out_dir, section_args)

        else:
            selected = pick_videos(videos)
            success = 0
            for i in selected:
                v = videos[i]
                print(f"\n{W}  ── Downloading: {v['title']}{RST}")
                ok = download_video(v["url"], cookie_args, ua, out_dir, section_args)
                if ok:
                    success += 1

            print(f"\n{G}  ✔  {success}/{len(selected)} video(s) downloaded to:{RST}")
            print(f"     {out_dir}\n")

    else:
        # Manual stream URL
        stream_url = guide_manual_url()
        download_video(stream_url, cookie_args, ua, out_dir, section_args)

    # Cleanup temp cookie file
    if tmp_cookie_file and os.path.exists(tmp_cookie_file):
        os.remove(tmp_cookie_file)

    input("Press Enter to exit...")


if __name__ == "__main__":
    main()
