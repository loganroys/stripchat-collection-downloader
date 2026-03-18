# 📥 Stripchat Video Downloader (from your collection)

<div align="center">

![Version](https://img.shields.io/badge/version-2.1-blue)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey)
![Python](https://img.shields.io/badge/python-3.10%2B-yellow)
![License](https://img.shields.io/badge/license-MIT-green)
![Powered by](https://img.shields.io/badge/powered%20by-yt--dlp-red)

**A simple, free, open-source Windows CMD tool to download videos from your personal Stripchat collection.**  
No complicated setup. No GUI. Just run, answer a few questions, and your video downloads automatically.

</div>

> ⚠️ **Disclaimer:** This tool is for personal use only. Only use it to download content
> you have legitimate access to through your own account. The author is not responsible
> for any misuse, Terms of Service violations, or legal issues arising from the use of this tool. Redistributing downloaded content without permission may be illegal in your country.
---

## 📋 Table of Contents

- [What Does This Tool Do?](#-what-does-this-tool-do)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [How to Use](#-how-to-use)
- [How to Get Your Cookies](#-how-to-get-your-cookies)
- [How to Get the Stream URL](#-how-to-get-the-direct-stream-url-method-2)
- [Partial / Clip Download](#-partial--clip-download)
- [Troubleshooting](#-troubleshooting)
- [FAQ](#-faq)
- [License](#-license)

---

## 🎯 What Does This Tool Do?

This tool lets you download videos from **your own personal Stripchat collection** directly to your PC, saved as an **MP4 file** at the **best available quality**.

### How it works in simple words:
1. You run the tool in CMD
2. You give it your browser cookies (so it can access your private collection)
3. You give it the collection URL or the direct video stream URL
4. It downloads the video and saves it to your PC

### What it does NOT do:
- ❌ It does not download videos you don't have access to
- ❌ It does not bypass any paywalls
- ❌ It does not store your password or personal data anywhere

---

## 💻 Requirements

Before using the tool, you need these 3 things installed on your PC:

| # | Tool | Why you need it | How to get it |
|---|------|----------------|---------------|
| 1 | **Python 3.10+** | Runs the script | [python.org/downloads](https://www.python.org/downloads/) — ⚠️ tick **"Add Python to PATH"** during install |
| 2 | **yt-dlp** | Does the actual downloading | Installed automatically when you run `install.bat` |
| 3 | **ffmpeg** | Merges video + audio into MP4 | `winget install --id Gyan.FFmpeg` in CMD |

### Check if Python is installed:
Open CMD and type:
```
python --version
```
You should see something like `Python 3.12.3` — if yes, you're good ✅

### Check if ffmpeg is installed:
```
ffmpeg -version
```
You should see a long output starting with `ffmpeg version ...` ✅

---

## 📦 Installation

### Step 1 — Download the tool
Click the green **Code** button at the top of this page → **Download ZIP** → Extract it anywhere on your PC  
For example: `C:\Tools\stripchat-downloader\`

### Step 2 — Run the installer (one time only)
Double-click **`install.bat`**

This will:
- Install `yt-dlp` automatically via pip
- Check if `ffmpeg` is available
- Tell you if anything is missing

You should see at the end:
```
[OK] Python found.
[OK] ffmpeg found.
=====================================================
  Done!  Double-click run.bat to start the tool.
=====================================================
```

### Step 3 — Run the tool
Double-click **`run.bat`** every time you want to download a video.

---

## 🚀 How to Use

When you double-click `run.bat`, a CMD window opens and walks you through 4 steps:

---

### Step 1 of 4 — Authentication (Cookies)

The tool needs your browser session cookies to access your private collection.

```
─── Step 1 of 4 · Authentication ────────────────────────────

  How do you want to provide your session cookies?
  1  Paste raw cookie string  (from browser DevTools → Network → Cookie header)
  2  Point to a cookies.txt file  (exported with "Get cookies.txt LOCALLY")

  > Enter 1 or 2:
```

Type `1` or `2` and press Enter. See the [How to Get Your Cookies](#-how-to-get-your-cookies) section below for detailed instructions.

---

### Step 2 of 4 — Choose How to Pick Your Video

```
─── Step 2 of 4 · Choose How to Pick Your Video ─────────────

  1  Give me the collection URL → I'll list all videos so you can pick
       Example: https://stripchat.com/collection/ModelName/

  2  I already have the direct stream URL → paste it and download immediately
       (use this if Method 1 doesn't list videos)

  > Enter 1 or 2:
```

**Method 1 — Auto List (recommended, try this first)**

Type `1`, then paste a URL like:
```
https://stripchat.com/collection/Christy_Sea/
```

The tool will fetch the page and show you a numbered list of all videos:
```
  Found 12 video(s) in this collection:

    1  Video title one here...
    2  Another video title here...
    3  Third video title...
    4  Fourth video...
   ...

  > Enter video number(s) to download:
```

You can then:
- Type `3` → downloads only video #3
- Type `1,4,7` → downloads videos 1, 4, and 7
- Type `2-5` → downloads videos 2 through 5
- Type `all` → downloads every video in the list

**Method 2 — Direct Stream URL (use if Method 1 fails)**

Type `2` and paste the direct `.m3u8` stream URL you got from your browser's DevTools.  
See the [How to Get the Stream URL](#-how-to-get-the-direct-stream-url-method-2) section for instructions.

---

### Step 3 of 4 — Output Folder

```
─── Step 3 of 4 · Output Folder ─────────────────────────────

  > Download folder (a path on your PC, NOT a URL) [C:\Users\YourName\Downloads\Stripchat]:
```

Just press **Enter** to use the default folder (`C:\Users\YourName\Downloads\Stripchat`).

Or type a custom path like:
```
D:\MyVideos
```
Then press Enter. The folder will be created automatically if it doesn't exist.

> ⚠️ **Common mistake:** Do NOT paste a website URL here. This field is a folder path on your computer.

---

### Step 4 of 4 — Clip / Partial Download

```
─── Step 4 of 4 · Clip / Partial Download ───────────────────

  > Download only a specific part of the video? (y/N):
```

- Press **Enter** or type `n` → downloads the full video
- Type `y` → lets you specify a start and end time

If you type `y`:
```
  > Start time (e.g. 00:05:30): 00:03:00
  > End   time (e.g. 00:15:00): 00:08:30
  [OK] Will clip 00:03:00 → 00:08:30
```

Accepted time formats:
- `00:05:30` → 5 minutes and 30 seconds
- `5:30` → also 5 minutes 30 seconds
- `330` → plain seconds (= 5 min 30 sec)

---

### Download starts automatically

After Step 4, the download begins:
```
══════════════════════════════════════════════════════
  Starting download …
  Output folder : C:\Users\YourName\Downloads\Stripchat
══════════════════════════════════════════════════════

[download]  23.4% of 1.20GiB at 4.50MiB/s ETA 00:03:45
```

When finished:
```
  ✔  Saved to: C:\Users\YourName\Downloads\Stripchat
```

Your video is saved as an **MP4 file** named after the video title.

---

## 🍪 How to Get Your Cookies

Cookies are small pieces of data that prove you are logged in to Stripchat. The tool needs them to access your private collection.

### Method A — Raw Cookie String (quick)

1. Open **Google Chrome** and log in to **https://stripchat.com**
2. Press **F12** on your keyboard → DevTools panel opens
3. Click the **Network** tab at the top of DevTools
4. Press **F5** to reload the page
5. In the list of requests that appear, click on **any request** that says `stripchat.com`
6. On the right side, click **Headers**
7. Scroll down to **Request Headers**
8. Find the line that starts with **`Cookie:`**
9. Click on it and copy everything after the colon — it will look like a very long string:
```
_ga=GA1.1.xxxxx; session_id=abc123def456; user_token=xyz789...; ...
```
10. Paste this when the tool asks for your cookie string

### Method B — cookies.txt File (recommended, more reliable)

1. Open Chrome and go to the **Chrome Web Store**
2. Search for **"Get cookies.txt LOCALLY"** and install it
3. Log in to **https://stripchat.com**
4. Click the extension icon in your browser toolbar
5. Click **Export cookies for current site**
6. Save the file somewhere easy, for example: `C:\Users\YourName\Desktop\stripchat-cookies.txt`
7. When the tool asks for the file path, paste:
```
C:\Users\YourName\Desktop\stripchat-cookies.txt
```

> ⚠️ **Cookies expire** when you log out. If the download fails with a 403 error, log out and back in to Stripchat, then export fresh cookies.

---

## 🎬 How to Get the Direct Stream URL (Method 2)

Use this method if Method 1 (auto-list) fails to show your videos.

Since Stripchat collection pages don't change the URL when you click a video (it's a single-page app), you need to find the actual video stream URL from your browser's network traffic.

### Step by step:

**1.** Open **Chrome** or **Edge** and go to your Stripchat collection page  
Example: `https://stripchat.com/collection/modeluser/`

**2.** Press **F12** to open DevTools

**3.** Click the **Network** tab

**4.** In the **filter box** (🔍), type:
```
m3u8
```
This filters the list to show only video stream requests

**5.** Click the 🚫 button to clear old requests

**6.** Now **click the video** you want to download on the Stripchat page  
(Don't close DevTools while doing this)

**7.** New items will appear in the Network list — look for one that:
- Ends in `.m3u8`
- OR contains the word `playlist`
- OR contains the word `master`

It will look like one of these:
```
playlist.m3u8
master.m3u8
index.m3u8
```

**8.** **Right-click** on it → hover over **Copy** → click **Copy URL**

**9.** The full URL looks something like:
```
https://hls-pull.stripchat.com/hls/stream_12345abcde/playlist.m3u8
```
or
```
https://edge-vod.stripchat.com/recorded/AbCdEf123456/master.m3u8
```

**10.** Paste this URL into the tool when it asks for the stream URL

> ⚠️ If nothing appears in the Network tab after clicking the video, try pressing the **Play button** on the video player. This triggers the stream request.

---

## ✂️ Partial / Clip Download

You can download just a portion of a video instead of the whole thing.

**Example — download only from minute 5 to minute 10:**
```
  > Download only a specific part of the video? (y/N): y
  > Start time (e.g. 00:05:30): 00:05:00
  > End   time (e.g. 00:15:00): 00:10:00
  [OK] Will clip 00:05:00 → 00:10:00
```

**Example — download from 1 hour 30 minutes to 1 hour 45 minutes:**
```
  > Start time: 01:30:00
  > End   time: 01:45:00
```

**Example — using plain seconds:**
```
  > Start time: 300    ← = 5 minutes
  > End   time: 600    ← = 10 minutes
```

The output will be a clean MP4 file cut exactly at those times.

---

## 🔧 Troubleshooting

| Problem                    | Cause                               | Fix                                                 |
|----------------------------|-------------------------------------|-----------------------------------------------------|
| `python is not recognized` | Python not installed or not in PATH | Reinstall Python and tick **"Add Python to PATH"**  |
| `yt-dlp is not recognized` | yt-dlp not installed | Run `install.bat` again |
| `ffmpeg is not recognized` | ffmpeg not installed | Run `winget install --id Gyan.FFmpeg` in a new CMD window |
| Download fails / ERROR 403 | Cookies expired | Log out and back in on Stripchat, export fresh cookies |
| Nothing appears in Network tab | Video not triggered yet | Click the video play button first |
| Method 1 shows 0 videos | Site loaded via JavaScript | Use Method 2 (direct stream URL) instead |
| CMD window closes instantly | Script error or wrong path | Right-click `run.bat` → **Open With** → **Command Prompt**  |
| Output folder error | You pasted a URL instead of a path | At the folder step, press Enter for the default path |
| Video has no audio | ffmpeg issue | Make sure ffmpeg is installed and in PATH |

### Still not working?

Run yt-dlp manually in CMD with the `--verbose` flag to see full error details:
```
yt-dlp --verbose --cookies "C:\path\to\cookies.txt" "YOUR_VIDEO_URL"
```

### Update yt-dlp

Sites change how they deliver video frequently. If downloads suddenly stop working, updating yt-dlp usually fixes it:
```
pip install --upgrade yt-dlp
```

---

## ❓ FAQ

**Q: Is this tool safe to use?**  
A: Yes. It runs entirely on your PC, uses no external servers, and never sends your cookies or data anywhere except directly to Stripchat to fetch your own videos.

**Q: Does it save my password?**  
A: No. The tool never asks for your password. It only uses session cookies, which expire when you log out.

**Q: What video quality does it download?**  
A: Always the best available quality (original). You cannot choose lower quality — why would you want to?

**Q: Can I download multiple videos at once?**  
A: Yes! When Method 1 lists your videos, type `1,3,5` or `2-6` or `all` to select multiple.

**Q: What format is the output file?**  
A: Always MP4, regardless of how the site streams the video internally (HLS/m3u8 is converted automatically).

**Q: My cookies keep expiring, what do I do?**  
A: This is normal — Stripchat sessions expire after some time. Just log out, log back in, and export fresh cookies before downloading.

**Q: Can I use this on Mac or Linux?**  
A: The `.bat` files are Windows-only, but the Python script `stripchat_dl.py` works on any OS. Just run:
```
python stripchat_dl.py
```

**Q: The video title has weird characters in the filename — is that normal?**  
A: Yes, Windows automatically replaces characters that aren't allowed in filenames (like `/`, `?`, `*`). The video itself is fine.

---

## 📁 File Structure

```
stripchat-downloader/
│
├── stripchat_dl.py   ← Main Python script (the brain of the tool)
├── install.bat       ← Run once to install dependencies
├── run.bat           ← Double-click to start the tool
└── README.md         ← This file
```

---

## 🛠️ Built With

- [Python 3](https://www.python.org/) — scripting language
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — video downloading engine
- [ffmpeg](https://ffmpeg.org/) — video/audio merging

---

## 📄 License

MIT License — free to use, modify, and share.  


---

<div align="center">
Made with loganroys❤️ — If this tool helped you, consider giving it a ⭐ on GitHub!
</div>
