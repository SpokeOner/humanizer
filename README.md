# Roblox Account Humanizer

Automated tool to humanize Roblox accounts by randomizing avatars, colors, and descriptions.

## Features

- Randomizes avatar body scales and proportions
- Applies random skin tones and colors
- Randomly changes bio descriptions (10% chance)
- Equips free clothing items (hair, shirts, pants, shoes)
- Supports proxy rotation
- Multi-threaded processing (200 concurrent workers)
- Color-coded console output

## Requirements

- Python 3.7+
- curl-cffi
- colorama

## Installation

1. Clone the repository:
```bash
git clone https://github.com/SpokeOner/humanizer.git
cd humanizer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Setup

1. Edit `cookies.txt` and add your Roblox cookies (one per line):
```
_|WARNING:-DO-NOT-SHARE-THIS.-Sharing-this-will-allow-someone-to-log-in-as-you-and-to-steal-your-ROBUX-and-items.|_...
```

2. (Optional) Edit `proxies.txt` and add your proxies (one per line):
```
http://proxy.example.com:8080
http://user:pass@proxy.example.com:8080
```

## Usage

Run the script:
```bash
python humanizer.py
```

Successfully humanized accounts will be saved to `output/cookies.txt`.

## Notes

- The script processes all cookies in `cookies.txt` concurrently
- Proxies are optional but recommended for large batches
- Output directory is created automatically
- Failed accounts are silently skipped

## Disclaimer

This tool is for educational purposes only. Use responsibly and in accordance with Roblox's Terms of Service.

