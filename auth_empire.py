"""One-click OAuth connector for VALOREM LEDGER (@ValoremLedger) on Google Cloud Project #3.

Run this AFTER creating the YouTube channel 'Valorem Ledger':
    python auth_empire.py

It borrows Project #3's OAuth client credentials from 09_Neon_Velocity (never prints secrets),
opens your browser on http://localhost:8799, verifies the channel title & handle, saves
brain/youtube_token.json, and uploads YOUTUBE_TOKEN_B64 directly to HeatoX/empire-autopsy-auto.
"""
from __future__ import annotations

import base64
import json
import subprocess
import sys
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

ROOT = Path(__file__).resolve().parent
TOKEN_OUT = ROOT / "brain" / "youtube_token.json"
PROJECT3_REF = ROOT.parent / "09_Neon_Velocity" / "brain" / "youtube_token.json"
GH_REPO = "HeatoX/empire-autopsy-auto"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/youtube.force-ssl",
]


def main() -> None:
    if not PROJECT3_REF.is_file():
        print(f"ERROR: Missing Project #3 OAuth template at {PROJECT3_REF}")
        sys.exit(1)

    ref_data = json.loads(PROJECT3_REF.read_text(encoding="utf-8"))
    if not ref_data.get("client_id") or not ref_data.get("client_secret"):
        print("ERROR: Project #3 OAuth template missing client_id or client_secret.")
        sys.exit(1)

    client_config = {
        "installed": {
            "client_id": ref_data["client_id"],
            "client_secret": ref_data["client_secret"],
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "redirect_uris": ["http://localhost:8799/"],
        }
    }

    print("Opening browser to authorize VALOREM LEDGER (@ValoremLedger)...")
    print("IMPORTANT: Select the NEW 'Valorem Ledger' Brand Account / channel!")
    flow = InstalledAppFlow.from_client_config(client_config, SCOPES)
    creds = flow.run_local_server(port=8799, prompt="select_account consent", access_type="offline")

    yt = build("youtube", "v3", credentials=creds)
    ch = yt.channels().list(part="snippet", mine=True).execute()
    items = ch.get("items") or []
    if not items:
        print("ERROR: No YouTube channel found on the selected account.")
        sys.exit(1)
    snip = items[0]["snippet"]
    print(f"VERIFIED CHANNEL: {snip.get('title')} ({snip.get('customUrl', 'no handle')}) [id={items[0]['id']}]")

    TOKEN_OUT.parent.mkdir(parents=True, exist_ok=True)
    token_json = creds.to_json()
    TOKEN_OUT.write_text(token_json, encoding="utf-8")
    print(f"Saved local token -> {TOKEN_OUT}")

    b64 = base64.b64encode(token_json.encode("utf-8")).decode("ascii")
    res = subprocess.run(
        ["gh", "secret", "set", "YOUTUBE_TOKEN_B64", "-R", GH_REPO],
        input=b64, text=True, capture_output=True,
    )
    if res.returncode == 0:
        print(f"Uploaded YOUTUBE_TOKEN_B64 to GitHub repo {GH_REPO}!")
    else:
        print(f"WARNING: gh secret set failed: {res.stderr.strip()}")
        sys.exit(res.returncode)


if __name__ == "__main__":
    main()
