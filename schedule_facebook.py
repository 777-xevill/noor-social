"""Schedule every Noor post on Facebook's own servers (Meta publishes them; no bot, PC can be off).
Usage: schedule_facebook.py "2026-12-23 12:00" [first_key]   -> 2 a day at 12:00 and 20:00 Asia/Dhaka, file-name order.
Writes results to state/facebook_scheduled.json so a re-run skips what's already scheduled."""
import json, sys
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from bot.publisher import make_context
from bot.content import load_posts, render
from bot.platforms import build
from bot.net import request

ctx = make_context(); posts, errs = load_posts(ctx.cfg.tz); fb = build(ctx)["facebook"]
assert not errs, errs
start = datetime.strptime(sys.argv[1], "%Y-%m-%d %H:%M").replace(tzinfo=ctx.cfg.tz)
only = sys.argv[2] if len(sys.argv) > 2 else None
log_path = Path(__file__).parent / "state" / "facebook_scheduled.json"
done = json.loads(log_path.read_text()) if log_path.exists() else {}
page = fb.secret("FACEBOOK_PAGE_ID"); tok = fb.secret("FACEBOOK_PAGE_TOKEN"); v = ctx.cfg.graph_version

slots, t = [], start
while len(slots) < len(posts):
    slots.append(t); t = t.replace(hour=20) if t.hour == 12 else (t + timedelta(days=1)).replace(hour=12)

for key, due in zip(sorted(posts), slots):
    if key in done or (only and key != only):
        continue
    r = render(posts[key], "facebook", ctx.cfg.platform("facebook")); ts = str(int(due.timestamp()))
    try:
        st = fb._post(f"{page}/video_reels", {"upload_phase": "start"}); vid = st["video_id"]
        data = open(r.media_paths[0], "rb").read()
        request("POST", f"https://rupload.facebook.com/video-upload/{v}/{vid}", "facebook", data=data, timeout=600,
                headers={"Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(len(data))})
        fb._post(f"{page}/video_reels", {"upload_phase": "finish", "video_id": vid, "video_state": "SCHEDULED",
                                         "scheduled_publish_time": ts, "description": r.text})
        res = {"kind": "reel", "id": vid}
    except Exception as e:
        print(f"  reel failed for {key} ({str(e)[:160]}); scheduling as a regular video")
        with open(r.media_paths[0], "rb") as f:
            out = fb._post(f"{page}/videos", {"description": r.text, "title": r.title[:250], "published": "false",
                                              "scheduled_publish_time": ts}, files={"source": f},
                           base=fb.base.replace("graph.", "graph-video."))
        res = {"kind": "video", "id": out["id"]}
    res["due"] = due.isoformat(); done[key] = res
    log_path.write_text(json.dumps(done, indent=1)); print("OK", key, res)
