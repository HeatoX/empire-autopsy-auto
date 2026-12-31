"""Valorem Ledger (@ValoremLedger) — Autonomous $0 Business & Tech Empires Runner (5000% v2)."""

from __future__ import annotations

import argparse
import datetime
import json
import logging
import os
import random
import re
import time
import urllib.parse
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import requests

from empire_engine import (
    _call_gemini_json,
    build_empire_short_ass,
    build_synced_srt,
    fetch_empire_cinema_clips,
    generate_empire_thumbnail,
    generate_long_empire_script,
    generate_short_empire_script,
    mix_empire_audio,
    render_empire_video,
    synthesize_empire_voice,
)
from topics_catalog import EMPIRE_TOPICS

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s", datefmt="%H:%M:%S")
logger = logging.getLogger("ValoremLedger.Runner")

ROOT = Path(__file__).resolve().parent
STATE_FILE = ROOT / "brain" / "state.json"
TOKEN_FILE = ROOT / "brain" / "youtube_token.json"

BINANCE_REF_URL = "https://www.binance.com/register?ref=62934241"
EBAY_EPN_PARAMS = "mkcid=1&mkrid=711-53200-19255-0&siteid=0&campid=5338932253&customid=valorem-ledger&toolid=10001&mkevt=1"


def build_ebay_book_link(company_or_title: str) -> str:
    query = urllib.parse.quote_plus(f"{(company_or_title or 'corporate history').strip()} business book")
    return f"https://www.ebay.com/sch/i.html?_nkw={query}&{EBAY_EPN_PARAMS}"


def build_affiliate_block(company_or_title: str, compact: bool = False) -> str:
    ebay_url = build_ebay_book_link(company_or_title)
    if compact:
        return (
            f"💰 Build your investing foundation on Binance (official signup link):\n"
            f"👉 {BINANCE_REF_URL}\n\n"
            f"📚 Books on this case (eBay): {ebay_url}\n\n"
            f"Disclosure: Affiliate links (Binance & eBay Partner Network) may earn a commission at no extra cost to you. "
            f"Educational business history only — not financial or investment advice."
        )
    return (
        f"💰 START INVESTING & TRACKING MARKETS ON BINANCE:\n"
        f"👉 {BINANCE_REF_URL}\n\n"
        f"📚 READ THE BOOKS BEHIND THIS CASE (eBay):\n"
        f"👉 {ebay_url}\n\n"
        f"Disclosure: Some links above are affiliate links (Binance & eBay Partner Network). "
        f"If you sign up or make a purchase through them, this channel may earn a commission at no extra cost to you. "
        f"Content is strictly educational business history — not financial, legal, or investment advice."
    )


def _load_state() -> Dict[str, Any]:
    if STATE_FILE.is_file():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"used_titles": [], "total_published": 0}


def _save_state(state: Dict[str, Any]) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def _pick_topic(state: Dict[str, Any], forced: str = "") -> Dict[str, Any]:
    """Always prioritizes lowest available launch_tier (1 -> 2 -> 3) so the first 10 uploads are household icons."""
    if forced:
        return {"pillar": "corporate_collapses", "launch_tier": 1, "company": forced[:40], "title": forced, "hook": "High-stakes corporate history."}
    used = {u.lower().strip() for u in state.get("used_titles", [])}
    fresh = [t for t in EMPIRE_TOPICS if str(t["title"]).lower().strip() not in used]
    if fresh:
        min_tier = min(int(t.get("launch_tier", 3)) for t in fresh)
        tier_pool = [t for t in fresh if int(t.get("launch_tier", 3)) == min_tier]
        try:
            gb_p = ROOT / "brain" / "growth_brain.json"
            if gb_p.is_file():
                rec = json.loads(gb_p.read_text(encoding="utf-8")).get("ai_recommendations") or {}
                win = {w.lower() for s in (rec.get("topics_to_double_down") or []) for w in re.findall(r"[a-zA-Z]{4,}", str(s))}
                bad = {w.lower() for s in (rec.get("angles_to_avoid") or []) for w in re.findall(r"[a-zA-Z]{4,}", str(s))}
                if win or bad:
                    scored = []
                    for item in tier_pool:
                        tw = {w.lower() for w in re.findall(r"[a-zA-Z]{4,}", f"{item['title']} {item['pillar']} {item['hook']}")}
                        scored.append((max(0.2, 1.0 + 2.2 * len(tw & win) - 0.8 * len(tw & bad)), item))
                    scored.sort(key=lambda x: x[0], reverse=True)
                    top = scored[:5]
                    return random.choices([x[1] for x in top], weights=[x[0] for x in top], k=1)[0]
        except Exception:
            pass
        return random.choice(tier_pool)
    try:
        gen = _call_gemini_json(
            f"Generate 1 brand-new high-CTR English corporate collapse, tech monopoly, luxury scarcity, or Wall Street history topic NOT in {list(used)[-20:]}. "
            f'Return JSON: {{"pillar": "corporate_collapses", "company": "Company Name", "title": "sharp documentary title", "hook": "1 sentence factual thesis"}}',
            temperature=0.85,
        )
        if gen.get("title"):
            gen.setdefault("company", gen["title"][:35])
            gen.setdefault("launch_tier", 3)
            return gen
    except Exception:
        pass
    return random.choice(EMPIRE_TOPICS)


def _compute_publish_at_iso(mode: str) -> Optional[str]:
    """Schedule premiere at US business peak hour (Shorts: 16:00 UTC / 12 PM VET, Longs: 20:00 UTC / 4 PM VET)."""
    now = datetime.datetime.now(datetime.timezone.utc)
    hour, minute = (16, 0) if mode == "short" else (20, 0)
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if (target - now).total_seconds() < 900:
        return None
    return target.strftime("%Y-%m-%dT%H:%M:%SZ")


def _post_engagement_comment(yt: Any, video_id: str, question: str) -> None:
    """Post 1 sharp debate comment + Binance link to spark algorithmic comment velocity."""
    q = (question or "Which empire should we dissect next — and who was really to blame?").strip()[:160]
    body_txt = (
        f"💬 {q}\n\n"
        f"📈 Start investing & tracking global markets on Binance: {BINANCE_REF_URL}\n"
        f"(Affiliate link — educational business history only, not financial advice.)"
    )
    try:
        yt.commentThreads().insert(
            part="snippet",
            body={
                "snippet": {
                    "videoId": video_id,
                    "topLevelComment": {"snippet": {"textOriginal": body_txt}},
                }
            },
        ).execute()
        logger.info("Posted engagement debate comment on video %s.", video_id)
    except Exception as exc:
        logger.warning("Engagement comment skipped (non-fatal): %s", str(exc)[:110])


def _upload_to_youtube(
    video_path: Path,
    title: str,
    description: str,
    tags: List[str],
    thumbnail_path: Optional[Path] = None,
    privacy: str = "public",
    publish_at_iso: Optional[str] = None,
    pinned_question: str = "",
) -> str:
    if not TOKEN_FILE.is_file() or TOKEN_FILE.stat().st_size < 20:
        logger.info("No OAuth token found; skipping upload.")
        return ""
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    creds = Credentials.from_authorized_user_file(str(TOKEN_FILE))
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")

    yt = build("youtube", "v3", credentials=creds)
    status_body: Dict[str, Any] = {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "embeddable": True}
    if publish_at_iso and privacy == "public":
        status_body["privacyStatus"] = "private"
        status_body["publishAt"] = publish_at_iso
        logger.info("Scheduled US business peak premiere: %s", publish_at_iso)

    body = {
        "snippet": {
            "title": title[:98],
            "description": description[:4900],
            "tags": tags[:25],
            "categoryId": "27",  # Education
            "defaultLanguage": "en",
            "defaultAudioLanguage": "en",
        },
        "status": status_body,
    }
    media = MediaFileUpload(str(video_path), mimetype="video/mp4", chunksize=8 * 1024 * 1024, resumable=True)
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    resp, fails = None, 0
    while resp is None:
        try:
            _, resp = req.next_chunk()
        except Exception as exc:
            fails += 1
            if fails > 6:
                raise
            logger.warning("Upload retry %d: %s", fails, str(exc)[:100])
            time.sleep(5 * fails)

    vid = resp["id"]
    url = f"https://youtu.be/{vid}"
    logger.info("Uploaded to YouTube: %s", url)
    if thumbnail_path and thumbnail_path.is_file():
        try:
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(thumbnail_path), mimetype="image/jpeg")).execute()
            logger.info("Thumbnail applied.")
        except Exception as exc:
            logger.warning("Thumbnail skipped: %s", exc)
    # Only post comment if video is immediately public (scheduled private videos reject comments until live)
    if privacy == "public" and not publish_at_iso:
        _post_engagement_comment(yt, vid, pinned_question)
    return url


def _notify_telegram(title: str, url: str, mode: str, dur_min: float, publish_at_iso: Optional[str] = None, error_msg: str = "") -> None:
    tok, cid = os.getenv("TELEGRAM_BOT_TOKEN", "").strip(), os.getenv("TELEGRAM_CHAT_ID", "").strip()
    if not tok or not cid:
        return
    if error_msg:
        msg = f"⚠️ *VALOREM LEDGER — Error en ejecución ({mode})*\n{error_msg[:600]}"
    else:
        sched = f"\n📅 Estreno pico EE. UU.: {publish_at_iso}" if publish_at_iso else ""
        tag = "🏛️💰 *VALOREM LEDGER — Corporate Documentary*" if mode == "long" else "🏛️⚡ *VALOREM LEDGER — Business Short*"
        msg = f"{tag}\n\n🎬 *{title}*\n⏱️ Duración: {dur_min:.1f} min{sched}\n" + (f"🔗 YouTube: {url}" if url else "ℹ️ Render local completado (sin token OAuth).")
    tg_url = f"https://api.telegram.org/bot{tok}/sendMessage"
    for att in range(1, 4):
        try:
            r = requests.post(tg_url, json={"chat_id": cid, "text": msg[:3900], "parse_mode": "Markdown"}, timeout=25)
            if r.status_code != 200:
                requests.post(tg_url, json={"chat_id": cid, "text": msg[:3900].replace("*", "")}, timeout=25)
            return
        except Exception as exc:
            if att < 3:
                time.sleep(3 * att)
            else:
                logger.warning("Telegram error after 3 attempts: %s", exc)


def main() -> None:
    parser = argparse.ArgumentParser(description="Valorem Ledger — $0 Autonomous Business & Tech Empires Studio (5000% v2)")
    parser.add_argument("--mode", choices=["long", "short"], default="short")
    parser.add_argument("--title", type=str, default="")
    parser.add_argument("--upload-youtube", action="store_true")
    parser.add_argument("--privacy", type=str, default=os.getenv("YOUTUBE_PRIVACY", "public"))
    parser.add_argument("--publish-now", action="store_true", help="Skip peak-hour publishAt scheduling")
    args = parser.parse_args()

    publish_at_iso = None if (args.publish_now or args.privacy != "public") else _compute_publish_at_iso(args.mode)
    t0 = time.time()
    state = _load_state()
    topic = _pick_topic(state, forced=args.title)
    out_dir = ROOT / "output" / f"{args.mode}_{int(t0)}"
    out_dir.mkdir(parents=True, exist_ok=True)

    ai_ht = ""
    gb_p = ROOT / "brain" / "growth_brain.json"
    if gb_p.is_file():
        try:
            rec_ht = (json.loads(gb_p.read_text(encoding="utf-8")).get("ai_recommendations") or {}).get("recommended_hashtags") or []
            ai_ht = " " + " ".join(h if str(h).startswith("#") else f"#{h}" for h in rec_ht[:4])
        except Exception:
            pass

    try:
        if args.mode == "long":
            pkg = generate_long_empire_script(topic)
            ch_texts = [str(c.get("narration") or "") for c in pkg["chapters"]]
            narration = "\n\n".join(ch_texts)
            voice_mp3, word_timings, ch_starts = synthesize_empire_voice(ch_texts, out_dir / "voice.mp3", is_short=False)
            impact_times = [s + 0.34 for s in ch_starts[1:5]]
            audio_m4a, total_dur, v_dur = mix_empire_audio(voice_mp3, out_dir / "master.m4a", is_short=False, impact_times=impact_times)
            srt_file = build_synced_srt(narration, v_dur, out_dir / "subs.srt", words_per_line=7, word_timings=word_timings, audio_delay_sec=0.34)

            ch_queries: List[str] = [str(q).strip() for q in (pkg.get("hook_queries") or []) if str(q).strip()]
            for ch in pkg["chapters"]:
                if isinstance(ch.get("video_queries"), list):
                    ch_queries.extend(str(q).strip() for q in ch["video_queries"] if str(q).strip())
            ch_queries.extend(pkg.get("video_queries") or [])
            clips = fetch_empire_cinema_clips(ch_queries, str(topic.get("pillar", "corporate_collapses")), out_dir / "clips", 1920, 1080, count=34)
            video_mp4, thumb_bg, ch_timestamps = render_empire_video(
                clips, audio_m4a, total_dur, out_dir / "empire_doc.mp4", srt_file,
                1920, 1080, chapters=pkg["chapters"], chart_data=pkg.get("chart_data"), dossier_card=pkg.get("dossier_card"),
            )
            thumb_jpg = generate_empire_thumbnail(
                thumb_bg, pkg.get("thumbnail_headline") or "EMPIRE FALL", out_dir / "thumb.jpg", chart_data=pkg.get("chart_data"),
            )

            ch_lines = []
            for sec, ch_t in (ch_timestamps or []):
                mm, ss = divmod(max(0, int(sec)), 60)
                ch_lines.append(f"{mm:02d}:{ss:02d} {ch_t}")
            if not ch_lines:
                ch_step = max(45, int(v_dur // max(1, len(pkg["chapters"]))))
                for ci, ch in enumerate(pkg["chapters"]):
                    mm, ss = divmod(ci * ch_step, 60)
                    ch_lines.append(f"{mm:02d}:{ss:02d} {ch.get('chapter_title', f'Part {ci+1}')}")

            yt_title = pkg.get("youtube_title") or str(topic["title"])
            aff_block = build_affiliate_block(str(topic.get("company") or yt_title), compact=False)
            yt_desc = (
                f"🏛️ {pkg.get('description_intro', topic['hook'])}\n\n"
                f"{aff_block}\n\n"
                f"⏱️ CHAPTERS:\n" + "\n".join(ch_lines) + "\n\n"
                f"🔔 Subscribe to @ValoremLedger for deep dives into billion-dollar collapses, tech monopolies, and Wall Street history.\n\n"
                f"#BusinessDocumentary #CorporateCollapse #WallStreet #TechHistory #ValoremLedger{ai_ht}"
            )
            tags = list(dict.fromkeys((pkg.get("tags") or []) + ["business documentary", "corporate collapse", "wall street history", "tech monopolies", "valorem ledger"]))
            yt_url = _upload_to_youtube(
                video_mp4, yt_title, yt_desc, tags, thumb_jpg,
                privacy=args.privacy, publish_at_iso=publish_at_iso, pinned_question=str(pkg.get("pinned_comment_question") or ""),
            ) if args.upload_youtube else ""
            if args.upload_youtube and TOKEN_FILE.is_file() and not yt_url:
                raise RuntimeError("Failed uploading Long Business Documentary.")
            _notify_telegram(yt_title, yt_url, "long", total_dur / 60.0, publish_at_iso=publish_at_iso)
        else:
            pkg = generate_short_empire_script(topic)
            narration = pkg["narration"]
            hook_banner = pkg.get("hook_banner") or "CORPORATE AUTOPSY"
            money_stat = pkg.get("money_stat") or ""
            case_phases = pkg.get("case_phases") or []
            voice_mp3, word_timings, _ch_starts = synthesize_empire_voice(narration, out_dir / "voice_s.mp3", is_short=True)
            v_est = float(word_timings[-1]["end"]) if word_timings else 36.0
            audio_m4a, total_dur, v_dur = mix_empire_audio(voice_mp3, out_dir / "master_s.m4a", is_short=True, impact_times=[v_est * 0.44])
            ass_file = build_empire_short_ass(
                narration, v_dur, out_dir / "subs_s.ass",
                hook_banner=hook_banner, money_stat=money_stat, case_phases=case_phases,
                word_timings=word_timings, audio_delay_sec=0.06,
            )
            s_queries = list(pkg.get("hook_queries") or []) + list(pkg.get("video_queries") or [])
            clips = fetch_empire_cinema_clips(s_queries, str(topic.get("pillar", "corporate_collapses")), out_dir / "clips_s", 1080, 1920, count=16)
            video_mp4, _thumb_bg, _ch_ts = render_empire_video(
                clips, audio_m4a, total_dur, out_dir / "empire_short.mp4", ass_file,
                1080, 1920, chart_data=pkg.get("chart_data"),
            )

            yt_title = pkg.get("youtube_title") or f"{str(topic['title'])[:56]} #Business #Shorts"
            if "#shorts" not in yt_title.lower():
                yt_title = f"{yt_title[:86]} #Shorts"
            aff_block = build_affiliate_block(str(topic.get("company") or yt_title), compact=True)
            yt_desc = (
                f"🏛️ {pkg.get('description_intro', topic['hook'])}\n\n"
                f"{aff_block}\n\n"
                f"⚡ Subscribe to @ValoremLedger for daily business & Wall Street case files.\n\n"
                f"#BusinessDocumentary #WallStreet #CorporateCollapse #ValoremLedger #Shorts{ai_ht}"
            )
            tags = list(dict.fromkeys((pkg.get("tags") or []) + ["business", "corporate collapse", "wall street", "tech empires", "valorem ledger", "shorts"]))
            yt_url = _upload_to_youtube(
                video_mp4, yt_title, yt_desc, tags, None,
                privacy=args.privacy, publish_at_iso=publish_at_iso, pinned_question=str(pkg.get("pinned_comment_question") or ""),
            ) if args.upload_youtube else ""
            if args.upload_youtube and TOKEN_FILE.is_file() and not yt_url:
                raise RuntimeError("Failed uploading Business Short.")
            _notify_telegram(yt_title, yt_url, "short", total_dur / 60.0, publish_at_iso=publish_at_iso)

        state.setdefault("used_titles", []).append(topic["title"])
        state["total_published"] = int(state.get("total_published", 0)) + 1
        _save_state(state)
        logger.info("Valorem Ledger %s complete in %.1fs (tier=%s)", args.mode, time.time() - t0, topic.get("launch_tier"))
    except Exception as exc:
        _notify_telegram(str(topic.get("title", "")), "", args.mode, 0.0, error_msg=str(exc))
        raise


if __name__ == "__main__":
    main()
