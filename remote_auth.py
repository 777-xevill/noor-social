"""Connect an account whose owner is NOT at this computer (Noor: Alex signs in, Rifat runs this).

    python remote_auth.py link youtube          -> prints the link to send the account owner
    python remote_auth.py finish youtube CODE   -> swaps the code they send back for a lasting token,
                                                    saves it in .env and in GitHub Secrets

The link sends them to site/oauth.html on GitHub Pages, which shows a code. Google codes
expire after about 10 minutes, so run `finish` as soon as the code arrives.
"""
from __future__ import annotations

import subprocess
import sys
from urllib.parse import urlencode

import requests
from dotenv import dotenv_values, set_key

REDIRECT = "https://777-xevill.github.io/noor-social/site/oauth.html"
ENV = ".env"


def secret(name: str, value: str) -> None:
    set_key(ENV, name, value, quote_mode="never")
    r = subprocess.run(["gh", "secret", "set", name], input=value, text=True, capture_output=True)
    print(f"{name}: saved in .env{' and GitHub Secrets' if r.returncode == 0 else ' (GitHub failed: ' + r.stderr.strip() + ')'}")


def youtube_link(e: dict) -> str:
    return "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode({
        "client_id": e["YOUTUBE_CLIENT_ID"], "redirect_uri": REDIRECT, "response_type": "code",
        "access_type": "offline", "prompt": "consent",
        "scope": "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly"})


def youtube_finish(e: dict, code: str) -> None:
    t = requests.post("https://oauth2.googleapis.com/token", data={
        "code": code, "client_id": e["YOUTUBE_CLIENT_ID"], "client_secret": e["YOUTUBE_CLIENT_SECRET"],
        "redirect_uri": REDIRECT, "grant_type": "authorization_code"}, timeout=30).json()
    if "refresh_token" not in t:
        raise SystemExit(f"Google refused the code: {t.get('error_description') or t}")
    ch = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "snippet", "mine": "true"},
                      headers={"Authorization": f"Bearer {t['access_token']}"}, timeout=30).json()
    names = [c["snippet"]["title"] for c in ch.get("items", [])]
    print("Signed-in channel:", names or "none found (wrong Google account?)")
    secret("YOUTUBE_CLIENT_ID", e["YOUTUBE_CLIENT_ID"])
    secret("YOUTUBE_CLIENT_SECRET", e["YOUTUBE_CLIENT_SECRET"])
    secret("YOUTUBE_REFRESH_TOKEN", t["refresh_token"])


if __name__ == "__main__":
    action, platform, *rest = sys.argv[1:]
    env = dotenv_values(ENV)
    if (action, platform) == ("link", "youtube"):
        print(youtube_link(env))
    elif (action, platform) == ("finish", "youtube"):
        youtube_finish(env, rest[0].strip().removesuffix("#_"))
    else:
        raise SystemExit(__doc__)
