#!/usr/bin/env python3
import sys
import os
import re
import urllib.request
import urllib.error

# Der Default-Token aus deinem Bash-Skript (Fallback)
DEFAULT_SESSION = "53616c7465645f5ffc58dd1d89c351db52f197bb9b858f626b79197604c1ddbfeeaca212adddbda4a08417184cc2f2b3bbc73fc312302de786a479294e26d1ad"


def main():
    # 1. Argument-Check
    if len(sys.argv) != 2:
        day = input("Please provide a day number.")
        print(f"usage: {day} DAY")


    day_arg = day

    # 2. Validierung des Tages (01-25) via Regex
    if not re.match(r'^(0[1-9]|1[0-9]|2[0-5])$', day_arg):
        print(f"Argument '{day_arg}' is not a valid day.")
        sys.exit(1)

    # 3. Session Token holen (Environment Variable oder Hardcoded Fallback)
    session_token = os.environ.get("AOC_SESSION", DEFAULT_SESSION)

    if not session_token:
        print("No session token set in $AOC_SESSION.")
        sys.exit(1)

    # 4. URL und Pfad konstruieren
    # int() entfernt automatisch führende Nullen (äquivalent zu "10#$1" im Bash)
    day_num = int(day_arg)
    url = f"https://adventofcode.com/2025/day/{day_num}/input"

    # Ordnerpfad (z.B. "5/input.in")
    output_dir = str(day_num)
    output_file = os.path.join(output_dir, "input.in")

    # 5. Download durchführen
    print(f"Downloading input for Day {day_num}...")

    # Sicherstellen, dass der Ordner existiert (Verbesserung gegenüber Bash)
    os.makedirs(output_dir, exist_ok=True)

    req = urllib.request.Request(url)
    req.add_header("Cookie", f"session={session_token}")
    # User-Agent ist bei AoC gerne gesehen, um Blockierung zu vermeiden
    req.add_header("User-Agent", "Python AoC Downloader")

    try:
        with urllib.request.urlopen(req) as response:
            content = response.read()
            with open(output_file, 'wb') as f:
                f.write(content)
            print(f"Saved to {output_file}")

    except urllib.error.HTTPError as e:
        print(f"Error downloading: {e}")
        print("Check your session token or if the puzzle is already unlocked.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()