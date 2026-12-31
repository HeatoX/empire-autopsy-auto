"""Valorem Ledger (@ValoremLedger) — 5000% Supreme $0 Business, Tech & Corporate Empires Engine.

Upgrades v2 (Pre-Launch Supreme Edition):
- Millisecond-exact edge-tts WordBoundary karaoke captions (0ms drift on Shorts & Longs).
  Uses en-US-BrianMultilingualNeural (Shorts) & en-US-ChristopherNeural (Longs) — both verified WordBoundary OK.
- Open-loop cliffhanger scripting + structured chart_data, dossier_card, hook_queries & pinned_comment_question.
- Animated progressive Financial Chart MP4 (pure Pillow + FFmpeg left-to-right draw reveal, $0).
- Dark-mode Bloomberg/FT Dossier Evidence Card MP4 with subtle zoom/fade.
- Multi-stage Cinema Audio Mastering: opening sub-bass braam + newsroom clock ticks + dark minor pad (tremolo f>=0.12)
  + synced chapter/twist sub-bass hits + sidechain vocal ducking (-14 LUFS).
- Beat-locked Zero-Loop renderer with exact chapter timestamps, subtle bottom progress bar & smart exposure thumbnail picker.
- 9-12% CTR MagnatesMedia thumbnail engine with glowing vector stock curve (crash red / boom gold) + heavy outlined typography.
- ZERO HuggingFace ZeroGPU usage ($0/month).
"""

from __future__ import annotations

import asyncio
import io
import json
import logging
import math
import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

import requests
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageStat

logger = logging.getLogger("ValoremLedger.Engine")
ROOT = Path(__file__).resolve().parent

GOLD_RGB = (242, 184, 48)            # Bullion Gold #F2B830
CRIMSON_RGB = (230, 57, 70)          # Crash Crimson #E63946
CRIMSON_BRIGHT_RGB = (255, 69, 58)   # Alert Red #FF453A
OBSIDIAN_RGB = (7, 9, 14)            # Deep Obsidian #07090E

PILLAR_QUERIES: Dict[str, List[str]] = {
    "corporate_collapses": [
        "dark skyscraper night",
        "empty corporate office",
        "stock market crash screen",
        "business executive silhouette",
        "newspaper financial headline",
    ],
    "tech_monopolies": [
        "modern server data center",
        "semiconductor circuit macro",
        "futuristic city skyline night",
        "microchip laboratory cleanroom",
        "glass tech headquarters",
    ],
    "luxury_scarcity": [
        "luxury watch macro dark",
        "black sports car night",
        "luxury storefront window",
        "private jet runway night",
        "gold bars vault dark",
    ],
    "wall_street_heists": [
        "wall street skyline night",
        "trading floor charts dark",
        "counting hundred dollar bills",
        "bank vault steel door",
        "rainy city finance district",
    ],
}

_SPANISH_LEAK_RE = re.compile(
    r"(?:\b(?:el|la|los|las|para|con|por|del|una|unos|unas|como|cómo|qué|tu|tus|sus|"
    r"empresa|dinero|millones|colapso|quiebra|historia|imperio|mercado|acciones|banca|fraude)\b|[¿¡])",
    re.IGNORECASE,
)

_CRASH_TOKEN_RE = re.compile(
    r"(?:-\s*\$|-\s*\d|\b(?:CRASH|FALL|COLLAPSE|SCAM|FRAUD|LOST|DEAD|BANKRUPT|KILL(?:ED)?|WIPEOUT|MELTDOWN|DESTROY(?:ED)?|DOWN)\b)",
    re.IGNORECASE,
)


def _is_spanish_leak(text: str) -> bool:
    """Detect Spanish leakage in titles or narrations so @ValoremLedger stays 100% English."""
    s = f" {text or ''} "
    hits = _SPANISH_LEAK_RE.findall(s)
    return len(hits) >= 2 or any(ch in s for ch in ("¿", "¡", "ñ", "á", "é", "í", "ó", "ú"))


def _get_font_path(bold: bool = True, serif: bool = False) -> Optional[str]:
    if serif and bold:
        cands = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "C:/Windows/Fonts/georgiab.ttf", "C:/Windows/Fonts/timesbd.ttf", "C:/Windows/Fonts/segoeuib.ttf"]
    elif bold:
        cands = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
    else:
        cands = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    return next((f for f in cands if Path(f).is_file()), None)


def _fit_font(draw: ImageDraw.ImageDraw, text: str, max_width: int, start_size: int, min_size: int = 24, bold: bool = True, serif: bool = False) -> ImageFont.FreeTypeFont:
    fp = _get_font_path(bold=bold, serif=serif)
    sz = start_size
    while sz >= min_size:
        f = ImageFont.truetype(fp, sz) if fp else ImageFont.load_default()
        bb = draw.textbbox((0, 0), text, font=f)
        if (bb[2] - bb[0]) <= max_width or not fp:
            return f
        sz -= 2
    return ImageFont.truetype(fp, min_size) if fp else ImageFont.load_default()


def _wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int, max_lines: int = 3) -> List[str]:
    words = (text or "").split()
    lines: List[str] = []
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        bb = draw.textbbox((0, 0), cand, font=font)
        if (bb[2] - bb[0]) <= max_width or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
            if len(lines) >= max_lines - 1:
                break
    if cur:
        lines.append(cur)
    return lines[:max_lines]


def _load_growth_directives() -> str:
    gb_p = ROOT / "brain" / "growth_brain.json"
    if not gb_p.is_file():
        return ""
    try:
        rec = json.loads(gb_p.read_text(encoding="utf-8")).get("ai_recommendations") or {}
        if not rec:
            return ""
        return (
            "\nDAILY AUDIENCE INTELLIGENCE (NOTE: translate any ideas into 100% NATIVE AMERICAN ENGLISH — NEVER output Spanish!):\n"
            f"- Winning title formulas: {rec.get('winning_title_formulas', [])}\n"
            f"- Thumbnail CTR guidelines: {rec.get('thumbnail_guidelines', [])}\n"
            f"- Topics to double down on: {rec.get('topics_to_double_down', [])}\n"
            f"- Angles to avoid: {rec.get('angles_to_avoid', [])}\n"
        )
    except Exception:
        return ""


def _get_gemini_keys() -> List[str]:
    keys = [os.getenv(k, "").strip() for k in ("GEMINI_API_KEY", "GEMINI_API_KEY_1", "GEMINI_API_KEY_2", "GEMINI_API_KEY_3")]
    return [k for k in dict.fromkeys(keys) if k]


def _call_gemini_json(prompt: str, temperature: float = 0.7) -> Dict[str, Any]:
    keys = _get_gemini_keys()
    if not keys:
        raise RuntimeError("No GEMINI_API_KEY configured.")

    from google import genai
    from google.genai import types

    last_err: Optional[Exception] = None
    for round_idx in range(3):
        for model_id in ("gemini-flash-latest", "gemini-flash-lite-latest", "gemini-2.5-flash"):
            for key in keys:
                try:
                    client = genai.Client(api_key=key, http_options=types.HttpOptions(api_version="v1beta", timeout=45_000))
                    resp = client.models.generate_content(
                        model=model_id,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            temperature=temperature,
                            response_mime_type="application/json",
                            max_output_tokens=8192,
                        ),
                    )
                    txt = re.sub(r"^```(?:json)?\s*|\s*```$", "", (getattr(resp, "text", "") or "").strip(), flags=re.I)
                    if txt:
                        data = json.loads(txt)
                        if isinstance(data, list) and data and isinstance(data[0], dict):
                            return data[0]
                        if isinstance(data, dict):
                            return data
                except Exception as exc:
                    last_err = exc
                    logger.warning("Gemini (%s, r%d) error: %s", model_id, round_idx + 1, str(exc)[:110])
                    if "404" in str(exc):
                        break
        if round_idx < 2:
            time.sleep(10 * (round_idx + 1))
    raise RuntimeError(f"Gemini JSON failed: {last_err}")


def generate_long_empire_script(topic: Dict[str, Any]) -> Dict[str, Any]:
    gb = _load_growth_directives()
    prompt = f"""You are the lead investigative writer for 'Valorem Ledger' (@ValoremLedger), a premier US business documentary channel (style: MagnatesMedia meets ColdFusion & Bloomberg Originals).
CRITICAL LANGUAGE RULE: Output 100% native American English ONLY. NEVER write a single Spanish word even if notes contain Spanish.

Write a high-retention, fact-grounded 6-to-7-minute corporate documentary about:
COMPANY: "{topic.get('company', '')}"
TOPIC: "{topic['title']}"
CORE THESIS: "{topic['hook']}"
{gb}
RULES:
1. COLD OPEN (first 20s): Drop straight into the exact dollar figure, boardroom date, or breaking moment. NO "Hey guys" or "Welcome back".
2. STRUCTURE: Exactly 5 escalating chapters (The Empire, The Fatal Bet, Inside the Collapse, The Hidden Numbers, The Lesson). Each chapter MUST be 190 to 230 words (~1,000-1,150 words total = 6-7 min spoken, zero fluff).
3. OPEN-LOOP CLIFFHANGERS: Chapters 1, 2, 3, and 4 MUST end with a sharp unanswered question or tension bridge pulling viewers straight into the next chapter.
4. DATA VISUALS: Include well-known real approximate historical numbers for "chart_data" (4-5 milestone points) and "dossier_card" (1 pivotal dated headline moment). Do NOT fabricate fake quotes.
5. ENGAGEMENT: Include "pinned_comment_question" (1 sharp debate question under 140 chars) and "hook_queries" (2 dramatic opening stock queries for seconds 0-5).

Return ONLY valid JSON:
{{
  "youtube_title": "High-CTR English business documentary title (max 72 chars)",
  "thumbnail_headline": "BOLD 2-4 WORD HOOK (e.g. 'LOST $250 BILLION')",
  "description_intro": "2 sharp documentary sentences summarizing the case.",
  "tags": ["15 high-RPM English business/finance/Wall Street SEO tags"],
  "hook_queries": ["dramatic dark skyline", "stock screen red glow"],
  "chart_data": {{
    "title": "COMPANY VALUATION TIMELINE",
    "unit": "$B",
    "trend": "crash",
    "points": [{{"label": "2000", "value": 250}}, {{"label": "2007", "value": 150}}, {{"label": "2010", "value": 45}}, {{"label": "2013", "value": 7}}]
  }},
  "dossier_card": {{
    "date": "SEPTEMBER 2013",
    "headline": "MICROSOFT BUYS NOKIA PHONES FOR $7.2B",
    "subline": "DOWN OVER 90% FROM PEAK MARKET VALUE"
  }},
  "pinned_comment_question": "Sharp debate question for viewers (max 140 chars)?",
  "video_queries": ["q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8"],
  "chapters": [
    {{
      "chapter_title": "The Empire",
      "hud_ticker": "PEAK VALUE: $250B",
      "video_queries": ["dark skyscraper night", "wall street skyline", "corporate boardroom glass"],
      "narration": "190-230 words ending with a crisp open-loop bridge..."
    }}
  ]
}}"""
    for attempt in range(2):
        data = _call_gemini_json(prompt, temperature=0.68 if attempt == 0 else 0.45)
        if not data.get("chapters") or len(data["chapters"]) < 4:
            continue
        title = str(data.get("youtube_title") or "")
        sample_narr = " ".join(str(c.get("narration") or "") for c in data["chapters"][:2])
        if _is_spanish_leak(title) or _is_spanish_leak(sample_narr):
            logger.warning("Spanish leak detected in long script (attempt %d), retrying strictly in English...", attempt + 1)
            continue
        return data
    raise RuntimeError("Gemini failed to produce a valid 100% English long script.")


def generate_short_empire_script(topic: Dict[str, Any]) -> Dict[str, Any]:
    gb = _load_growth_directives()
    prompt = f"""You are the lead viral Short writer for 'Valorem Ledger' (@ValoremLedger — US Business, Tech & Corporate Empires, MagnatesMedia meets ColdFusion).
CRITICAL LANGUAGE RULE: Output 100% native American English ONLY. NEVER write a single Spanish word even if notes contain Spanish.

Write an ultra-tight, high-retention 35-to-42-second vertical YouTube Short (9:16) on:
COMPANY: "{topic.get('company', '')}"
TOPIC: "{topic['title']}"
CORE THESIS: "{topic['hook']}"
{gb}
VIRAL 1M+ VIEW BUSINESS SHORT RULES (STRICT):
1. 0.0-TO-1.5s SHOCK FINANCIAL HOOK: First sentence 7-10 words MAX — massive dollar figure, betrayal, or paradox. NO "Did you know", NO intros.
2. LENGTH: EXACTLY 88 to 104 words total (35-42 seconds spoken — dense, punchy, optimal for 95%+ retention!).
3. SEAMLESS LOOP ENDING: End with one devastating closing line that flows seamlessly back into the opening hook.
4. VISUAL HUD ELEMENTS:
   - "hook_banner": 3 to 5 UPPERCASE power words (e.g. "THE $250B BLIND SPOT")
   - "money_stat": 1 crisp financial figure (e.g. "-$250 BILLION", "$3.2 TRILLION", "STOCK: -92%")
   - "case_phases": EXACTLY 3 short uppercase milestones (max 26 chars each)
   - "chart_data": 3-4 approximate real milestone points for a 2.3s animated chart reveal mid-Short
   - "hook_queries": 2 dramatic vertical opening B-roll queries for seconds 0-4
   - "pinned_comment_question": 1 sharp debate question (max 130 chars)
5. VISUAL QUERIES: 8 crisp 2-3 word vertical English stock video queries matching each beat.

Return ONLY valid JSON:
{{
  "youtube_title": "Sharp viral English business title (max 56 chars) #Business #Shorts",
  "hook_banner": "3 TO 5 UPPERCASE POWER WORDS",
  "money_stat": "-$250 BILLION",
  "case_phases": ["PHASE 1 · ...", "PHASE 2 · ...", "PHASE 3 · ..."],
  "chart_data": {{
    "title": "VALUATION SHIFT",
    "unit": "$B",
    "trend": "crash",
    "points": [{{"label": "2007", "value": 150}}, {{"label": "2010", "value": 45}}, {{"label": "2013", "value": 7}}]
  }},
  "hook_queries": ["dark skyscraper vertical", "red stock chart screen"],
  "pinned_comment_question": "Sharp debate question (max 130 chars)?",
  "description_intro": "1-2 clear English sentences.",
  "tags": ["10 English business/finance/corporate SEO tags"],
  "narration": "88-104 words of crisp continuous English narration...",
  "video_queries": ["q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8"]
}}"""
    for attempt in range(2):
        data = _call_gemini_json(prompt, temperature=0.72 if attempt == 0 else 0.45)
        title = str(data.get("youtube_title") or "")
        narr = str(data.get("narration") or "")
        if not narr:
            continue
        if _is_spanish_leak(title) or _is_spanish_leak(narr):
            logger.warning("Spanish leak detected in Short script (attempt %d), retrying strictly in English...", attempt + 1)
            continue
        return data
    raise RuntimeError("Gemini failed to produce a valid 100% English Short script.")


def _clean_tts(text: str) -> str:
    txt = re.sub(r"\[[^\]]*\]", " ", text).replace("*", "").replace("#", "")
    return re.sub(r"\s+", " ", txt).strip()


def _probe_duration(p: Path) -> float:
    return float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(p)],
            text=True,
        ).strip()
        or 0.0
    )


async def _edge_tts_stream_words(text: str, out_mp3: Path, voice: str, rate: str, pitch: str, use_word_boundary: bool = True) -> List[Dict[str, Any]]:
    import edge_tts
    kw: Dict[str, Any] = {"text": text, "voice": voice, "rate": rate, "pitch": pitch}
    if use_word_boundary:
        kw["boundary"] = "WordBoundary"
    comm = edge_tts.Communicate(**kw)
    words: List[Dict[str, Any]] = []
    audio_buf = bytearray()
    async for chunk in comm.stream():
        ctype = chunk.get("type")
        if ctype == "audio":
            audio_buf.extend(chunk.get("data") or b"")
        elif ctype == "WordBoundary":
            w_txt = str(chunk.get("text") or "").strip()
            off = float(chunk.get("offset", 0)) / 1e7
            dur = float(chunk.get("duration", 0)) / 1e7
            if w_txt:
                words.append({"text": w_txt, "start": off, "end": off + max(0.06, dur)})
    if len(audio_buf) < 1200:
        raise RuntimeError(f"Empty audio returned by edge-tts ({voice})")
    out_mp3.write_bytes(bytes(audio_buf))
    return words


def synthesize_empire_voice(
    text_or_chapters: Union[str, List[str]],
    out_mp3: Path,
    is_short: bool = False,
) -> Tuple[Path, List[Dict[str, Any]], List[float]]:
    """Synthesize voice with millisecond-exact WordBoundary timestamps.

    Returns (out_mp3, word_timings, chapter_audio_starts).
    Verified WordBoundary voices on edge-tts 7.3.1:
    - Shorts: en-US-BrianMultilingualNeural (+4%, -2Hz)
    - Longs:  en-US-ChristopherNeural (-1%, -3Hz)
    """
    primary_voice = "en-US-BrianMultilingualNeural" if is_short else "en-US-ChristopherNeural"
    rate = "+4%" if is_short else "-1%"
    pitch = "-2Hz" if is_short else "-3Hz"
    fallback_voices = ["en-US-ChristopherNeural", "en-GB-RyanNeural"]

    segments: List[str] = (
        [_clean_tts(s) for s in text_or_chapters if _clean_tts(s)]
        if isinstance(text_or_chapters, list)
        else [_clean_tts(text_or_chapters)]
    )
    if not segments:
        raise RuntimeError("No narration text supplied to TTS.")

    # Split any overly long segment (>2200 chars) on sentence boundaries while keeping chapter start tracking
    chunks: List[Tuple[int, str]] = []
    for ch_idx, seg in enumerate(segments):
        sentences = re.split(r"(?<=[.!?])\s+", seg)
        buf = ""
        for s in sentences:
            if len(buf) + len(s) + 1 > 2200 and buf:
                chunks.append((ch_idx, buf.strip()))
                buf = s
            else:
                buf = f"{buf} {s}".strip()
        if buf:
            chunks.append((ch_idx, buf.strip()))

    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    parts: List[Path] = []
    all_words: List[Dict[str, Any]] = []
    chapter_starts: Dict[int, float] = {}
    cum_offset = 0.0

    for idx, (ch_idx, ch_txt) in enumerate(chunks, 1):
        if ch_idx not in chapter_starts:
            chapter_starts[ch_idx] = cum_offset
        p = out_mp3.parent / f"_tts_{idx:02d}.mp3"
        ok = False
        seg_words: List[Dict[str, Any]] = []
        voices_try = [primary_voice] + [v for v in fallback_voices if v != primary_voice]
        for attempt in range(4):
            v_use = voices_try[min(attempt, len(voices_try) - 1)]
            use_wb = attempt < 3
            try:
                seg_words = asyncio.run(
                    asyncio.wait_for(_edge_tts_stream_words(ch_txt, p, v_use, rate, pitch, use_word_boundary=use_wb), timeout=180)
                )
                if p.is_file() and p.stat().st_size > 1200:
                    ok = True
                    break
            except Exception as exc:
                logger.warning("TTS chunk %d attempt %d (%s, wb=%s) error: %s", idx, attempt + 1, v_use, use_wb, str(exc)[:90])
                time.sleep(1.8)
        if not ok:
            raise RuntimeError(f"Edge-TTS failed on chunk {idx}")

        dur = _probe_duration(p)
        for wt in seg_words:
            all_words.append({"text": wt["text"], "start": wt["start"] + cum_offset, "end": wt["end"] + cum_offset})
        cum_offset += dur
        parts.append(p)

    if len(parts) == 1:
        parts[0].replace(out_mp3)
    else:
        ct = out_mp3.parent / "_tts_concat.txt"
        ct.write_text("\n".join(f"file '{p.resolve().as_posix()}'" for p in parts), encoding="utf-8")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(ct), "-c", "copy", str(out_mp3)], check=True)
        for p in parts:
            p.unlink(missing_ok=True)
        ct.unlink(missing_ok=True)

    ch_starts_list = [chapter_starts.get(i, 0.0) for i in range(len(segments))]
    logger.info("TTS synthesized: %.2fs | %d exact WordBoundaries | %d chapters", cum_offset, len(all_words), len(ch_starts_list))
    return out_mp3, all_words, ch_starts_list


def mix_empire_audio(
    voice_mp3: Path,
    out_m4a: Path,
    is_short: bool = False,
    impact_times: Optional[List[float]] = None,
) -> Tuple[Path, float, float]:
    """Multi-stage Wall-Street cinema audio: braam + newsroom clock ticks + dark minor pad (tremolo f>=0.12) + synced hits (-14 LUFS)."""
    v_dur = _probe_duration(voice_mp3)
    total_dur = v_dur + (0.9 if is_short else 2.4)
    fade_out = 1.0 if is_short else 2.5
    fade_st = max(1.0, total_dur - fade_out)
    delay_ms = 60 if is_short else 340

    valid_hits = [float(t) for t in (impact_times or []) if 1.2 < float(t) < total_dur - 0.8][:4]

    fc_parts = [
        f"[0:a]aresample=44100,adelay={delay_ms}|{delay_ms},"
        f"highpass=f=65,equalizer=f=120:t=q:w=1.1:g=2.8,equalizer=f=3200:t=q:w=1.3:g=2.2,"
        f"acompressor=threshold=-20dB:ratio=2.6:attack=12:release=180:makeup=1.9,asplit=2[voice][sc]",
        # Opening sub-bass braam
        "sine=frequency=52:sample_rate=44100:duration=0.78,volume=0.26,lowpass=f=130,afade=t=in:st=0:d=0.015,afade=t=out:st=0.09:d=0.68[braam]",
        # Subtle newsroom ticker / clock micro-pulses in opening 3s
        "sine=frequency=1100:sample_rate=44100:duration=0.018,volume=0.032,afade=t=out:st=0.002:d=0.016,asplit=5[tk0][tk1][tk2][tk3][tk4]",
        "[tk0]adelay=500|500[tka]",
        "[tk1]adelay=1000|1000[tkb]",
        "[tk2]adelay=1500|1500[tkc]",
        "[tk3]adelay=2000|2000[tkd]",
        "[tk4]adelay=2500|2500[tke]",
        "[tka][tkb][tkc][tkd][tke]amix=inputs=5:normalize=0[ticks]",
        # Dark Wall-Street minor drone pad (ALL tremolo f >= 0.12!)
        f"sine=frequency=98:sample_rate=44100:duration={total_dur:.2f},tremolo=f=0.16:d=0.40,volume=0.025,lowpass=f=220,afade=t=in:st=0:d=0.6,afade=t=out:st={fade_st:.2f}:d={fade_out}[p1]",
        f"sine=frequency=146.83:sample_rate=44100:duration={total_dur:.2f},tremolo=f=0.13:d=0.45,volume=0.017,lowpass=f=280,afade=t=in:st=0:d=0.8,afade=t=out:st={fade_st:.2f}:d={fade_out}[p2]",
        f"sine=frequency=233.08:sample_rate=44100:duration={total_dur:.2f},tremolo=f=0.12:d=0.52,volume=0.011,lowpass=f=360,afade=t=in:st=0:d=1.2,afade=t=out:st={fade_st:.2f}:d={fade_out}[p3]",
        f"anoisesrc=color=pink:amplitude=0.015:sample_rate=44100:duration={total_dur:.2f},bandpass=f=480:width_type=h:w=320,afade=t=in:st=0:d=0.9,afade=t=out:st={fade_st:.2f}:d={fade_out}[air]",
        "[p1][p2][p3][air]amix=inputs=4:normalize=0[bed_raw]",
        "[bed_raw][sc]sidechaincompress=threshold=0.026:ratio=3.8:attack=24:release=360:makeup=1.0[bed_duck]",
    ]

    mix_inputs = ["[voice]", "[braam]", "[ticks]", "[bed_duck]"]
    for hi, ht in enumerate(valid_hits):
        ms = int(round(ht * 1000))
        lbl = f"hit{hi}"
        fc_parts.append(
            f"sine=frequency=52:sample_rate=44100:duration=0.65,volume=0.22,lowpass=f=125,"
            f"afade=t=in:st=0:d=0.012,afade=t=out:st=0.08:d=0.56,adelay={ms}|{ms}[{lbl}]"
        )
        mix_inputs.append(f"[{lbl}]")

    fc_parts.append(
        f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first:dropout_transition=2:normalize=0,"
        f"loudnorm=I=-14:TP=-1.2:LRA=8[aout]"
    )
    fc = ";".join(fc_parts)

    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", str(voice_mp3),
            "-filter_complex", fc,
            "-map", "[aout]",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{total_dur:.2f}",
            str(out_m4a),
        ],
        check=True,
    )
    return out_m4a, total_dur, v_dur


def _ass_ts(sec: float) -> str:
    sec = max(0.0, sec)
    cs = int(round((sec - int(sec)) * 100))
    if cs >= 100:
        sec += 1
        cs = 0
    s = int(sec)
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def _esc_ass(s: str) -> str:
    return (s or "").replace("\\", "").replace("{", "(").replace("}", ")")


def build_empire_short_ass(
    text: str,
    voice_dur: float,
    out_ass: Path,
    hook_banner: str = "",
    money_stat: str = "",
    case_phases: Optional[List[str]] = None,
    word_timings: Optional[List[Dict[str, Any]]] = None,
    audio_delay_sec: float = 0.06,
) -> Path:
    """Pro 1080x1920 Shorts ASS with millisecond-exact WordBoundary karaoke captions + HUD pills."""
    use_exact = bool(word_timings and len(word_timings) >= 5)
    is_crash = bool(_CRASH_TOKEN_RE.search(money_stat or ""))
    stat_outline = "&H004639E6" if is_crash else "&H0030B8F2"

    header = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        "PlayResX: 1080\n"
        "PlayResY: 1920\n"
        "ScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        "Style: EmpCap,DejaVu Sans,68,&H00FFFFFF,&H00FFFFFF,&H000E0907,&H9A000000,-1,0,0,0,100,100,1.4,0,1,5.4,3,5,70,70,0,1\n"
        "Style: HookBanner,DejaVu Sans,52,&H0030B8F2,&H0030B8F2,&H000E0907,&HD80E0907,-1,0,0,0,100,100,2.2,0,3,12,0,8,60,60,340,1\n"
        f"Style: StatPill,DejaVu Sans,46,&H00FFFFFF,&H00FFFFFF,{stat_outline},&HD80E0907,-1,0,0,0,100,100,2.0,0,3,11,0,8,60,60,345,1\n"
        "Style: PhasePill,DejaVu Sans,37,&H0030B8F2,&H0030B8F2,&H000E0907,&HDA0E0907,-1,0,0,0,100,100,1.8,0,3,10,0,8,60,60,345,1\n"
        "Style: BrandTag,DejaVu Sans,26,&H00C8E8FF,&H00C8E8FF,&H000E0907,&H80000000,-1,0,0,0,100,100,4.2,0,1,2.2,1,8,60,60,268,1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )

    events: List[str] = [f"Dialogue: 1,0:00:00.00,{_ass_ts(voice_dur + 0.9)},BrandTag,,0,0,0,,VALOREM LEDGER  ·  CASE FILE"]
    clean_banner = _esc_ass((hook_banner or "").upper().strip()[:32])
    if clean_banner:
        events.append(
            f"Dialogue: 2,0:00:00.00,0:00:02.45,HookBanner,,0,0,0,,"
            f"{{\\fad(100,240)\\t(0,160,\\fscx105\\fscy105)\\t(160,300,\\fscx100\\fscy100)}}{clean_banner}"
        )

    clean_stat = _esc_ass((money_stat or "").upper().strip()[:26])
    phases = [_esc_ass(str(ph).upper().strip()[:28]) for ph in (case_phases or []) if str(ph).strip()][:3]
    stat_end = min(11.0, max(5.5, voice_dur * 0.32))
    if clean_stat:
        events.append(f"Dialogue: 2,0:00:02.45,{_ass_ts(stat_end)},StatPill,,0,0,0,,{{\\fad(160,220)}}{clean_stat}")

    if phases:
        ph_start = stat_end if clean_stat else 2.6
        rem = max(3.0, voice_dur - ph_start - 0.6)
        slot = rem / len(phases)
        for idx, ph_txt in enumerate(phases):
            t0 = ph_start + idx * slot
            t1 = min(voice_dur + 0.4, t0 + slot - 0.12)
            label = ph_txt if ph_txt.startswith("PHASE") else f"PHASE {idx+1} · {ph_txt}"
            events.append(f"Dialogue: 2,{_ass_ts(t0)},{_ass_ts(t1)},PhasePill,,0,0,0,,{{\\fad(150,200)}}{label}")

    if use_exact and word_timings:
        groups: List[List[Dict[str, Any]]] = []
        i = 0
        while i < len(word_timings):
            chunk = word_timings[i : i + 3]
            if len(chunk) == 3 and sum(len(str(w["text"])) for w in chunk) > 18:
                chunk = word_timings[i : i + 2]
            groups.append(chunk)
            i += len(chunk)
        for g in groups:
            for active_idx, wt in enumerate(g):
                st = float(wt["start"]) + audio_delay_sec
                if active_idx + 1 < len(g):
                    en = max(st + 0.09, float(g[active_idx + 1]["start"]) + audio_delay_sec)
                else:
                    en = max(st + 0.12, float(wt["end"]) + audio_delay_sec + 0.04)
                rendered = []
                for j, item in enumerate(g):
                    uw = _esc_ass(str(item["text"]).upper())
                    if j == active_idx:
                        rendered.append(f"{{\\c&H0030B8F2&\\fscx109\\fscy109}}{uw}{{\\c&H00FFFFFF&\\fscx100\\fscy100}}")
                    else:
                        rendered.append(uw)
                events.append(f"Dialogue: 3,{_ass_ts(st)},{_ass_ts(en)},EmpCap,,0,0,0,,{' '.join(rendered)}")
    else:
        words = _clean_tts(text).split()
        if words:
            groups_s: List[List[str]] = []
            i = 0
            while i < len(words):
                chunk_s = words[i : i + 3]
                if len(chunk_s) == 3 and sum(len(w) for w in chunk_s) > 19:
                    chunk_s = words[i : i + 2]
                groups_s.append(chunk_s)
                i += len(chunk_s)

            def _w_weight(w: str) -> float:
                return max(2.5, len(w) + (5.2 if w.endswith((".", "!", "?")) else 0.0) + (2.3 if w.endswith((",", ";", "—")) else 0.0))

            total_w = float(sum(_w_weight(w) for g in groups_s for w in g)) or 1.0
            usable = max(3.0, voice_dur - 0.12)
            cur = audio_delay_sec
            for g in groups_s:
                for active_idx, w in enumerate(g):
                    w_dur = usable * (_w_weight(w) / total_w)
                    st, en = cur, cur + max(0.13, w_dur)
                    rendered = [
                        f"{{\\c&H0030B8F2&\\fscx108\\fscy108}}{_esc_ass(ww.upper())}{{\\c&H00FFFFFF&\\fscx100\\fscy100}}"
                        if j == active_idx
                        else _esc_ass(ww.upper())
                        for j, ww in enumerate(g)
                    ]
                    events.append(f"Dialogue: 3,{_ass_ts(st)},{_ass_ts(en)},EmpCap,,0,0,0,,{' '.join(rendered)}")
                    cur = en

    out_ass.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    return out_ass


def build_synced_srt(
    text: str,
    voice_dur: float,
    out_srt: Path,
    words_per_line: int = 7,
    word_timings: Optional[List[Dict[str, Any]]] = None,
    audio_delay_sec: float = 0.34,
) -> Path:
    def _ts(sec: float) -> str:
        sec = max(0.0, sec)
        ms = int(round((sec - int(sec)) * 1000))
        if ms >= 1000:
            sec += 1
            ms = 0
        s = int(sec)
        h, s = divmod(s, 3600)
        m, s = divmod(s, 60)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    blocks: List[str] = []
    if word_timings and len(word_timings) >= 6:
        for bi, i in enumerate(range(0, len(word_timings), words_per_line), 1):
            chunk = word_timings[i : i + words_per_line]
            st = float(chunk[0]["start"]) + audio_delay_sec
            en = max(st + 0.35, float(chunk[-1]["end"]) + audio_delay_sec + 0.04)
            line = " ".join(str(w["text"]) for w in chunk)
            blocks.append(f"{bi}\n{_ts(st)} --> {_ts(en)}\n{line}\n")
    else:
        words = _clean_tts(text).split()
        lines = [" ".join(words[i : i + words_per_line]) for i in range(0, len(words), words_per_line)]
        if not lines:
            return out_srt
        weights = [max(5, len(ln) + ln.count(".") * 6 + ln.count(",") * 3) for ln in lines]
        total_w = float(sum(weights))
        usable = max(3.0, voice_dur - 0.3)
        cur = audio_delay_sec
        for i, (ln, w) in enumerate(zip(lines, weights), 1):
            dt = usable * (w / total_w)
            blocks.append(f"{i}\n{_ts(cur)} --> {_ts(cur + max(0.45, dt - 0.04))}\n{ln}\n")
            cur += dt

    out_srt.write_text("\n".join(blocks), encoding="utf-8")
    return out_srt


def _vision_rank_candidates(cands: List[Dict[str, Any]], query: str) -> List[Dict[str, Any]]:
    if len(cands) <= 2:
        return cands
    keys = _get_gemini_keys()
    if not keys:
        return cands

    pool = cands[:4]
    imgs: List[Any] = []
    mapped: List[Dict[str, Any]] = []
    for v in pool:
        turl = str(v.get("thumb") or "").strip()
        if not turl:
            continue
        try:
            r = requests.get(turl, timeout=7)
            if r.status_code == 200 and len(r.content) > 1500:
                im = Image.open(io.BytesIO(r.content)).convert("RGB")
                im.thumbnail((448, 448))
                imgs.append(im)
                mapped.append(v)
        except Exception:
            continue

    if len(mapped) < 2:
        return cands

    prompt = (
        f"You are a senior film editor for 'Valorem Ledger' (dark, cinematic US business documentary in the style of Bloomberg Originals and MagnatesMedia). "
        f"Query: '{query}'. Attached are thumbnails 1..{len(mapped)}. "
        "Return the indices ordered from BEST to WORST cinematic corporate/financial match, rejecting cheesy corporate smiles, "
        "cartoon graphics, text-heavy slides, or off-topic scenes.\n"
        'Return ONLY JSON: {"order": [1, 2, 3]}'
    )
    try:
        from google import genai
        from google.genai import types
        for vk in keys[:2]:
            try:
                cli = genai.Client(api_key=vk, http_options=types.HttpOptions(api_version="v1beta", timeout=20_000))
                resp = cli.models.generate_content(
                    model="gemini-flash-lite-latest",
                    contents=[prompt, *imgs],
                    config=types.GenerateContentConfig(temperature=0.1, response_mime_type="application/json"),
                )
                raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", (getattr(resp, "text", "") or "").strip(), flags=re.I)
                order = json.loads(raw).get("order") or []
                ranked = [mapped[i - 1] for i in order if isinstance(i, int) and 1 <= i <= len(mapped)]
                if ranked:
                    used_ids = {v["uid"] for v in ranked}
                    return ranked + [v for v in cands if v["uid"] not in used_ids]
            except Exception:
                continue
    finally:
        for im in imgs:
            try:
                im.close()
            except Exception:
                pass
    return cands


def _search_pexels_candidates(query: str, orient: str, width: int, pexels_key: str, seen: set) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    if not pexels_key:
        return out
    try:
        r = requests.get(
            "https://api.pexels.com/videos/search",
            headers={"Authorization": pexels_key},
            params={"query": query, "orientation": orient, "per_page": 10, "size": "medium"},
            timeout=20,
        )
        if r.status_code != 200:
            return out
        for v in (r.json().get("videos") or []):
            uid = f"px_{v.get('id')}"
            if uid in seen or int(v.get("duration", 0)) < 3:
                continue
            files = [f for f in (v.get("video_files") or []) if f.get("file_type") == "video/mp4" and 720 <= int(f.get("width", 0)) <= 1920]
            if not files:
                files = [f for f in (v.get("video_files") or []) if f.get("file_type") == "video/mp4"]
            if not files:
                continue
            files.sort(key=lambda x: abs(int(x.get("width", 0)) - width))
            dl_url = files[0].get("link")
            if dl_url:
                out.append({"uid": uid, "url": dl_url, "thumb": v.get("image") or ""})
    except Exception as exc:
        logger.warning("Pexels query '%s' error: %s", query, str(exc)[:80])
    return out


def _search_pixabay_candidates(query: str, width: int, height: int, pixabay_key: str, seen: set) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    if not pixabay_key:
        return out
    try:
        r = requests.get(
            "https://pixabay.com/api/videos/",
            params={"key": pixabay_key, "q": query[:95], "per_page": 8, "safesearch": "true"},
            timeout=20,
        )
        if r.status_code != 200:
            return out
        for h in (r.json().get("hits") or []):
            uid = f"pb_{h.get('id')}"
            if uid in seen or int(h.get("duration", 0)) < 3:
                continue
            vids = h.get("videos") or {}
            best = vids.get("large") or vids.get("medium") or vids.get("small") or {}
            dl_url = best.get("url")
            bw, bh = int(best.get("width", 0)), int(best.get("height", 0))
            if not dl_url:
                continue
            if width > height and bh > bw * 1.1:
                continue
            thumb = f"https://i.vimeocdn.com/video/{h['picture_id']}_640x360.jpg" if h.get("picture_id") else ""
            out.append({"uid": uid, "url": dl_url, "thumb": thumb})
    except Exception as exc:
        logger.warning("Pixabay query '%s' error: %s", query, str(exc)[:80])
    return out


def fetch_empire_cinema_clips(
    queries: List[str],
    pillar: str,
    out_dir: Path,
    width: int,
    height: int,
    count: int = 16,
) -> List[Path]:
    pexels_key = os.getenv("PEXELS_API_KEY", "").strip()
    pixabay_key = os.getenv("PIXABAY_API_KEY", "").strip()
    if not pexels_key and not pixabay_key:
        raise RuntimeError("PEXELS_API_KEY or PIXABAY_API_KEY required.")

    orient = "landscape" if width >= height else "portrait"
    fallbacks = PILLAR_QUERIES.get(pillar, PILLAR_QUERIES["corporate_collapses"])
    all_q = list(dict.fromkeys(
        [q.strip() for q in (queries or []) if str(q).strip()]
        + fallbacks
        + ["manhattan skyscrapers night", "stock exchange screen dark", "corporate glass tower", "luxury office city night", "money finance closeup"]
    ))
    out_dir.mkdir(parents=True, exist_ok=True)
    clips: List[Path] = []
    seen = set()

    for q in all_q:
        if len(clips) >= count:
            break
        cands = _search_pexels_candidates(q, orient, width, pexels_key, seen)
        if pixabay_key and len(cands) < 4:
            cands.extend(_search_pixabay_candidates(q, width, height, pixabay_key, seen))
        if not cands:
            continue
        ranked = _vision_rank_candidates(cands, q)
        per_q_limit = 2 if count <= 18 else 3
        taken = 0
        for item in ranked:
            if len(clips) >= count or taken >= per_q_limit:
                break
            uid = item["uid"]
            if uid in seen:
                continue
            dst = out_dir / f"emp_{len(clips)+1:02d}_{uid}.mp4"
            try:
                with requests.get(item["url"], stream=True, timeout=45) as dr:
                    dr.raise_for_status()
                    with open(dst, "wb") as fp:
                        shutil.copyfileobj(dr.raw, fp)
                if dst.stat().st_size > 120_000:
                    seen.add(uid)
                    clips.append(dst)
                    taken += 1
                    logger.info("Valorem HD unique clip %d/%d ready (%s | q='%s')", len(clips), count, dst.name, q)
                else:
                    dst.unlink(missing_ok=True)
            except Exception as exc:
                dst.unlink(missing_ok=True)
                logger.warning("Download skipped (%s): %s", uid, str(exc)[:70])
    return clips


def _parse_chart_points(chart_data: Optional[Dict[str, Any]]) -> Tuple[str, str, str, List[Tuple[str, float]]]:
    if not isinstance(chart_data, dict):
        return "", "$B", "crash", []
    title = str(chart_data.get("title") or "VALUATION TIMELINE").upper().strip()[:36]
    unit = str(chart_data.get("unit") or "$B").strip()[:8]
    raw_pts = chart_data.get("points") or []
    pts: List[Tuple[str, float]] = []
    for p in raw_pts:
        if not isinstance(p, dict):
            continue
        lbl = str(p.get("label") or "").strip()[:10]
        try:
            val = float(p.get("value"))
        except Exception:
            continue
        if lbl:
            pts.append((lbl, val))
    if len(pts) < 2:
        return title, unit, "crash", []
    trend = str(chart_data.get("trend") or "").lower().strip()
    if trend not in ("crash", "boom"):
        trend = "crash" if pts[-1][1] < pts[0][1] else "boom"
    return title, unit, trend, pts[:6]


def _fmt_val(v: float, unit: str) -> str:
    num = f"{v:,.0f}" if abs(v) >= 10 or v == int(v) else f"{v:,.1f}"
    if unit.startswith("$"):
        return f"${num}{unit[1:]}"
    if unit == "%":
        return f"{num}%"
    return f"{num} {unit}".strip()


def render_animated_chart_mp4(
    chart_data: Optional[Dict[str, Any]],
    out_mp4: Path,
    width: int = 1920,
    height: int = 1080,
    dur: Optional[float] = None,
    fps: int = 24,
) -> Optional[Path]:
    """Pure Pillow + FFmpeg progressive left-to-right animated financial chart clip ($0)."""
    title, unit, trend, pts = _parse_chart_points(chart_data)
    if len(pts) < 2:
        return None

    is_short = height > width
    clip_dur = float(dur if dur is not None else (2.3 if is_short else 3.8))
    accent = CRIMSON_RGB if trend == "crash" else GOLD_RGB
    accent_glow = (230, 57, 70, 120) if trend == "crash" else (242, 184, 48, 120)
    fill_rgba = (230, 57, 70, 48) if trend == "crash" else (242, 184, 48, 48)

    # Background terminal canvas
    bg = Image.new("RGB", (width, height), OBSIDIAN_RGB)
    bd = ImageDraw.Draw(bg)

    if is_short:
        x0, x1 = 120, width - 100
        y0, y1 = 620, 1230
        bd.rounded_rectangle([54, 465, width - 54, 1345], radius=24, fill=(10, 13, 20), outline=(92, 72, 28), width=3)
        title_y, badge_y = 548, 502
        label_fs, val_fs, title_fs = 34, 38, 48
    else:
        x0, x1 = 230, width - 160
        y0, y1 = 290, height - 190
        bd.rectangle([60, 60, width - 60, height - 60], outline=(92, 72, 28), width=2)
        title_y, badge_y = 160, 108
        label_fs, val_fs, title_fs = 30, 34, 60

    fp_b = _get_font_path(bold=True)
    fp_sb = _get_font_path(bold=True, serif=True)
    f_badge = ImageFont.truetype(fp_b, 26 if not is_short else 28) if fp_b else ImageFont.load_default()
    f_title = _fit_font(bd, title, (width - 180) if is_short else (width - 280), title_fs, min_size=30, bold=True, serif=True)
    f_lbl = ImageFont.truetype(fp_b, label_fs) if fp_b else ImageFont.load_default()
    f_val = ImageFont.truetype(fp_b, val_fs) if fp_b else ImageFont.load_default()

    # Terminal badge & title
    badge_txt = "VALOREM LEDGER  ·  DATA TERMINAL"
    bb = bd.textbbox((0, 0), badge_txt, font=f_badge)
    bd.text(((width - (bb[2] - bb[0])) // 2, badge_y), badge_txt, font=f_badge, fill=GOLD_RGB)
    tb = bd.textbbox((0, 0), title, font=f_title)
    bd.text(((width - (tb[2] - tb[0])) // 2, title_y), title, font=f_title, fill=(248, 250, 252))

    # Plot gridlines & Y ticks
    vals = [p[1] for p in pts]
    v_min = 0.0 if min(vals) >= 0 else min(vals) * 1.15
    v_max = max(vals) * 1.18 if max(vals) > 0 else max(vals) + 10.0
    v_span = max(1e-6, v_max - v_min)

    for gi in range(5):
        frac = gi / 4.0
        gy = int(y1 - frac * (y1 - y0))
        bd.line([(x0, gy), (x1, gy)], fill=(34, 42, 58), width=2)
        gv = v_min + frac * v_span
        gt = _fmt_val(gv, unit)
        gb = bd.textbbox((0, 0), gt, font=f_lbl)
        if not is_short:
            bd.text((x0 - (gb[2] - gb[0]) - 20, gy - (gb[3] - gb[1]) // 2 - 2), gt, font=f_lbl, fill=(145, 155, 175))

    bd.line([(x0, y1), (x1, y1)], fill=(120, 128, 145), width=3)

    # Compute screen coords
    coords: List[Tuple[int, int, str, float]] = []
    for i, (lbl, val) in enumerate(pts):
        px = int(x0 + (x1 - x0) * (i / max(1, len(pts) - 1)))
        py = int(y1 - ((val - v_min) / v_span) * (y1 - y0))
        coords.append((px, py, lbl, val))
        lb = bd.textbbox((0, 0), lbl, font=f_lbl)
        bd.text((px - (lb[2] - lb[0]) // 2, y1 + 18), lbl, font=f_lbl, fill=(210, 218, 232))

    # Foreground curve overlay (revealed progressively left -> right!)
    fg = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    poly_pts = [(c[0], c[1]) for c in coords]
    area_pts = [(coords[0][0], y1)] + poly_pts + [(coords[-1][0], y1)]

    area_ov = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ImageDraw.Draw(area_ov).polygon(area_pts, fill=fill_rgba)
    fg = Image.alpha_composite(fg, area_ov)

    glow_ov = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ImageDraw.Draw(glow_ov).line(poly_pts, fill=accent_glow, width=18 if not is_short else 22, joint="curve")
    fg = Image.alpha_composite(fg, glow_ov.filter(ImageFilter.GaussianBlur(radius=8)))

    fd = ImageDraw.Draw(fg)
    fd.line(poly_pts, fill=(*accent, 255), width=7 if not is_short else 9, joint="curve")

    for px, py, _lbl, val in coords:
        r = 12 if not is_short else 15
        fd.ellipse([px - r, py - r, px + r, py + r], fill=OBSIDIAN_RGB, outline=(*accent, 255), width=5)
        vt = _fmt_val(val, unit)
        vb = fd.textbbox((0, 0), vt, font=f_val)
        vw, vh = vb[2] - vb[0], vb[3] - vb[1]
        tx = max(x0 - 10, min(width - vw - 40, px - vw // 2))
        ty = max(y0 - 46, py - vh - 26)
        fd.rounded_rectangle([tx - 10, ty - 5, tx + vw + 10, ty + vh + 7], radius=8, fill=(7, 9, 14, 225), outline=(*accent, 210), width=2)
        fd.text((tx, ty), vt, font=f_val, fill=(248, 250, 252, 255))

    full_img = Image.alpha_composite(bg.convert("RGBA"), fg).convert("RGB")
    bg_png = out_mp4.with_suffix(".bg.png")
    full_png = out_mp4.with_suffix(".full.png")
    bg.save(bg_png, format="PNG")
    full_img.save(full_png, format="PNG")

    reveal_dur = max(0.8, clip_dur - 1.15)
    fade_out_st = max(0.4, clip_dur - 0.35)
    # Native FFmpeg xfade wipeleft/wiperight: 0 moving labels, 0 seams, 500fps CPU reveal from bg -> full chart!
    fc = (
        f"[0:v]format=yuv420p,fps={fps}[bg];"
        f"[1:v]format=yuv420p,fps={fps}[full];"
        f"[bg][full]xfade=transition=wiperight:duration={reveal_dur:.2f}:offset=0.18,"
        f"fade=t=in:st=0:d=0.30,fade=t=out:st={fade_out_st:.2f}:d=0.35[vout]"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-loop", "1", "-t", f"{clip_dur:.2f}", "-i", str(bg_png),
            "-loop", "1", "-t", f"{clip_dur:.2f}", "-i", str(full_png),
            "-filter_complex", fc, "-map", "[vout]",
            "-r", str(fps), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-an",
            str(out_mp4),
        ],
        check=True,
    )
    bg_png.unlink(missing_ok=True)
    full_png.unlink(missing_ok=True)
    return out_mp4


def render_dossier_card_mp4(
    dossier_card: Optional[Dict[str, Any]],
    out_mp4: Path,
    width: int = 1920,
    height: int = 1080,
    dur: float = 3.4,
    fps: int = 24,
) -> Optional[Path]:
    """Dark-mode Bloomberg/FT press dossier evidence card MP4."""
    if not isinstance(dossier_card, dict):
        return None
    headline = str(dossier_card.get("headline") or "").upper().strip()
    if not headline:
        return None
    date_txt = str(dossier_card.get("date") or "ARCHIVE RECORD").upper().strip()[:28]
    subline = str(dossier_card.get("subline") or "").upper().strip()[:64]
    accent = CRIMSON_RGB if _CRASH_TOKEN_RE.search(f"{headline} {subline}") else GOLD_RGB

    im = Image.new("RGB", (width, height), OBSIDIAN_RGB)
    d = ImageDraw.Draw(im)
    # Subtle outer frame + centered dossier box
    d.rectangle([58, 58, width - 58, height - 58], outline=(48, 54, 68), width=2)
    bx0, by0, bx1, by1 = 190, 210, width - 190, height - 210
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=18, fill=(13, 17, 26), outline=accent, width=3)
    d.rectangle([bx0, by0, bx0 + 18, by1], fill=accent)

    fp_b = _get_font_path(bold=True)
    fp_sb = _get_font_path(bold=True, serif=True)
    f_k = ImageFont.truetype(fp_b, 30) if fp_b else ImageFont.load_default()
    f_h = ImageFont.truetype(fp_sb, 66) if fp_sb else ImageFont.load_default()
    f_s = ImageFont.truetype(fp_b, 30) if fp_b else ImageFont.load_default()
    f_f = ImageFont.truetype(fp_b, 22) if fp_b else ImageFont.load_default()

    # Header seal
    k_txt = f"CASE EVIDENCE  ·  {date_txt}"
    d.text((bx0 + 68, by0 + 58), k_txt, font=f_k, fill=GOLD_RGB)
    d.line([(bx0 + 68, by0 + 108), (bx1 - 68, by0 + 108)], fill=(58, 66, 84), width=2)

    # Wrapped headline
    h_lines = _wrap_text(d, headline, f_h, (bx1 - bx0) - 140, max_lines=3)
    hy = by0 + 165
    for ln in h_lines:
        d.text((bx0 + 68, hy), ln, font=f_h, fill=(248, 250, 252))
        hy += 84

    # Subline highlight
    if subline:
        d.line([(bx0 + 68, by1 - 148), (bx0 + 360, by1 - 148)], fill=accent, width=4)
        d.text((bx0 + 68, by1 - 122), subline, font=f_s, fill=accent)

    # Source footer
    d.text((bx0 + 68, by1 - 56), "VALOREM LEDGER  ·  HISTORICAL CORPORATE ARCHIVE", font=f_f, fill=(130, 140, 160))

    png_p = out_mp4.with_suffix(".png")
    im.save(png_p, format="PNG")

    fade_out_st = max(0.4, dur - 0.35)
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(png_p),
            "-vf", f"scale={width}:{height},fps={fps},fade=t=in:st=0:d=0.35,fade=t=out:st={fade_out_st:.2f}:d=0.35,format=yuv420p",
            "-t", f"{dur:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-an", str(out_mp4),
        ],
        check=True,
    )
    png_p.unlink(missing_ok=True)
    return out_mp4


def _render_chapter_card_png(part_num: int, title: str, ticker: str, out_png: Path, width: int = 1920, height: int = 1080) -> Path:
    im = Image.new("RGB", (width, height), OBSIDIAN_RGB)
    d = ImageDraw.Draw(im)
    d.rectangle([56, 56, width - 56, height - 56], outline=(105, 80, 28), width=2)
    cy = height // 2

    fp_b = _get_font_path(bold=True)
    fp_r = _get_font_path(bold=False)
    f_k = ImageFont.truetype(fp_b, 30) if fp_b else ImageFont.load_default()
    f_m = ImageFont.truetype(fp_b, 28) if fp_b else ImageFont.load_default()
    f_f = ImageFont.truetype(fp_r, 24) if fp_r else ImageFont.load_default()

    kt = f"CASE FILE  ·  CHAPTER 0{part_num}"
    kb = d.textbbox((0, 0), kt, font=f_k)
    d.text(((width - (kb[2] - kb[0])) // 2, cy - 125), kt, font=f_k, fill=GOLD_RGB)

    tt = (title or f"Part {part_num}").upper()
    f_t = _fit_font(d, tt, width - 220, 74, min_size=38, bold=True, serif=True)
    tb = d.textbbox((0, 0), tt, font=f_t)
    d.text(((width - (tb[2] - tb[0])) // 2, cy - 48), tt, font=f_t, fill=(248, 250, 252))

    accent = CRIMSON_RGB if _CRASH_TOKEN_RE.search(ticker or "") else GOLD_RGB
    d.line([(width // 2 - 150, cy + 56), (width // 2 + 150, cy + 56)], fill=accent, width=3)

    if ticker:
        mt = ticker.upper()[:32]
        mb = d.textbbox((0, 0), mt, font=f_m)
        mw = mb[2] - mb[0]
        mx = (width - mw) // 2
        d.rounded_rectangle([mx - 28, cy + 84, mx + mw + 28, cy + 138], radius=12, fill=(14, 17, 26), outline=accent, width=2)
        d.text((mx, cy + 95), mt, font=f_m, fill=accent)
    else:
        ft = "VALOREM LEDGER  ·  CORPORATE DOCUMENTARY"
        fb = d.textbbox((0, 0), ft, font=f_f)
        d.text(((width - (fb[2] - fb[0])) // 2, cy + 88), ft, font=f_f, fill=(175, 180, 190))

    im.save(out_png, format="PNG")
    return out_png


def _render_hud_pill_png(ticker: str, out_png: Path, width: int = 1920, height: int = 1080) -> Optional[Path]:
    txt = (ticker or "").upper().strip()[:32]
    if not txt:
        return None
    fp_b = _get_font_path(bold=True)
    f = ImageFont.truetype(fp_b, 26) if fp_b else ImageFont.load_default()
    im = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    bb = d.textbbox((0, 0), txt, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x0, y0 = 56, 56
    bw, bh = tw + 56, th + 26
    accent = (230, 57, 70, 240) if _CRASH_TOKEN_RE.search(txt) else (242, 184, 48, 235)
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=10, fill=(7, 9, 14, 215), outline=accent, width=2)
    d.rounded_rectangle([x0 + 5, y0 + 8, x0 + 11, y0 + bh - 8], radius=3, fill=accent)
    d.text((x0 + 24, y0 + 11), txt, font=f, fill=(248, 248, 245, 255))
    im.save(out_png, format="PNG")
    return out_png


def _pick_best_thumbnail_frame(clips: List[Path], work: Path) -> Path:
    """Extract candidate frames from first 4 clips and pick the most dramatic well-exposed frame."""
    best_path: Optional[Path] = None
    best_score = -1.0
    for ci, src in enumerate(clips[:4]):
        fp = work / f"cand_bg_{ci}.jpg"
        try:
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.2", "-i", str(src), "-vframes", "1", "-q:v", "2", str(fp)],
                check=True,
            )
            if not fp.is_file():
                continue
            stat = ImageStat.Stat(Image.open(fp).convert("L"))
            mean_b = stat.mean[0]
            std_c = stat.stddev[0]
            # Reward strong contrast & well-exposed cinematic mid-dark luminance (ideal 45..135)
            exposure_pen = abs(mean_b - 85.0) * 0.45
            score = std_c * 1.4 - exposure_pen
            if score > best_score:
                best_score = score
                best_path = fp
        except Exception:
            continue
    if best_path and best_path.is_file():
        return best_path
    fallback = work / "thumb_bg.jpg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.8", "-i", str(clips[0]), "-vframes", "1", "-q:v", "2", str(fallback)], check=True)
    return fallback


def render_empire_video(
    clips: List[Path],
    audio_m4a: Path,
    total_dur: float,
    out_mp4: Path,
    srt_path: Path,
    width: int = 1920,
    height: int = 1080,
    chapters: Optional[List[Dict[str, Any]]] = None,
    chart_data: Optional[Dict[str, Any]] = None,
    dossier_card: Optional[Dict[str, Any]] = None,
) -> Tuple[Path, Path, List[Tuple[int, str]]]:
    """Beat-locked ZERO-LOOP renderer with chapter cards, animated chart, dossier card, gold progress bar & exact chapter timestamps."""
    if not clips:
        raise RuntimeError("No HD stock clips downloaded.")

    work = out_mp4.parent / "_cinema"
    work.mkdir(parents=True, exist_ok=True)
    is_short = height > width
    fps = 30 if is_short else 24
    fd = 0.16 if is_short else 0.30

    ch_list = (chapters or []) if not is_short else []
    card_dur = 2.8 if ch_list else 0.0

    chart_mp4 = render_animated_chart_mp4(chart_data, work / "anim_chart.mp4", width, height, dur=2.3 if is_short else 3.8, fps=fps)
    chart_dur = _probe_duration(chart_mp4) if (chart_mp4 and chart_mp4.is_file()) else 0.0

    dossier_mp4 = (
        render_dossier_card_mp4(dossier_card, work / "dossier_card.mp4", width, height, dur=3.4, fps=fps)
        if not is_short
        else None
    )
    dossier_dur = _probe_duration(dossier_mp4) if (dossier_mp4 and dossier_mp4.is_file()) else 0.0

    specials_total = len(ch_list) * card_dur + chart_dur + dossier_dur
    body_dur = max(float(len(clips)) * 2.0, total_dur - specials_total)
    clip_dur = max(2.0 if is_short else 4.2, body_dur / len(clips))

    ch_insert: Dict[int, Tuple[int, Dict[str, Any]]] = {}
    if ch_list:
        step = max(1, len(clips) // len(ch_list))
        for ci, ch in enumerate(ch_list):
            ch_insert[min(len(clips) - 1, ci * step)] = (ci + 1, ch)

    chart_idx = min(len(clips) - 1, 4 if is_short else max(3, int(len(clips) * 0.42)))
    dossier_idx = min(len(clips) - 1, max(5, int(len(clips) * 0.68)))

    norm_clips: List[Path] = []
    chapter_timestamps: List[Tuple[int, str]] = []
    cur_t = 0.0
    active_hud_ticker = ""
    hud_clips_left = 0

    for idx, src in enumerate(clips):
        if idx in ch_insert:
            pnum, ch = ch_insert[idx]
            chapter_timestamps.append((int(round(cur_t)), str(ch.get("chapter_title") or f"Part {pnum}")))
            cp = _render_chapter_card_png(pnum, ch.get("chapter_title", ""), ch.get("hud_ticker", ""), work / f"ch_{pnum:02d}.png", width, height)
            cm = work / f"ch_{pnum:02d}.mp4"
            subprocess.run(
                [
                    "ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(cp),
                    "-vf", f"scale={width}:{height},fps={fps},fade=t=in:st=0:d=0.35,fade=t=out:st={card_dur - 0.35:.2f}:d=0.35,format=yuv420p",
                    "-t", f"{card_dur:.2f}",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-an", str(cm),
                ],
                check=True,
            )
            norm_clips.append(cm)
            cur_t += card_dur
            active_hud_ticker = str(ch.get("hud_ticker") or "")
            hud_clips_left = 2

        if chart_mp4 and idx == chart_idx:
            norm_clips.append(chart_mp4)
            cur_t += chart_dur

        if dossier_mp4 and idx == dossier_idx:
            norm_clips.append(dossier_mp4)
            cur_t += dossier_dur

        dst = work / f"seg_{idx:02d}.mp4"
        hud_png = None
        if not is_short and hud_clips_left > 0 and active_hud_ticker:
            hud_png = _render_hud_pill_png(active_hud_ticker, work / f"hud_{idx:02d}.png", width, height)
            hud_clips_left -= 1

        base_vf = (
            f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},"
            f"fps={fps},eq=brightness=-0.04:contrast=1.16:saturation=1.06,vignette=PI/4.8,"
            f"fade=t=in:st=0:d={fd:.2f},fade=t=out:st={max(0.2, clip_dur - fd):.2f}:d={fd:.2f},format=yuv420p"
        )
        if hud_png and hud_png.is_file():
            fc = (
                f"[0:v]{base_vf}[bg];"
                f"[1:v]format=rgba,fade=t=in:st=0.2:d=0.25:alpha=1,fade=t=out:st={max(0.6, clip_dur - 0.5):.2f}:d=0.35:alpha=1[hud];"
                "[bg][hud]overlay=0:0:format=auto[vout]"
            )
            subprocess.run(
                [
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-stream_loop", "-1", "-i", str(src), "-loop", "1", "-i", str(hud_png),
                    "-t", f"{clip_dur:.2f}", "-filter_complex", fc, "-map", "[vout]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-an", str(dst),
                ],
                check=True,
            )
        else:
            subprocess.run(
                [
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-stream_loop", "-1", "-i", str(src), "-t", f"{clip_dur:.2f}",
                    "-vf", base_vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-an", str(dst),
                ],
                check=True,
            )
        norm_clips.append(dst)
        cur_t += clip_dur

    thumb_bg = _pick_best_thumbnail_frame(clips, work)

    concat_txt = work / "reel.txt"
    concat_txt.write_text("\n".join(f"file '{p.resolve().as_posix()}'" for p in norm_clips), encoding="utf-8")
    reel_mp4 = work / "reel_base.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(reel_mp4)], check=True)

    sub_esc = srt_path.resolve().as_posix().replace(":", r"\:")
    if srt_path.suffix.lower() == ".ass":
        vf_sub = f"ass='{sub_esc}'"
    else:
        fsize = 20 if width >= height else 18
        margin_v = 56 if width >= height else 112
        style = (
            f"FontName=DejaVu Sans,FontSize={fsize},Bold=1,PrimaryColour=&H00F8FAFC,"
            f"OutlineColour=&H000E0907,BorderStyle=1,Outline=2.2,Shadow=1,Alignment=2,MarginV={margin_v}"
        )
        vf_sub = f"subtitles='{sub_esc}':force_style='{style}'"

    # Subtle bottom retention gold progress bar on Longs + zero-loop clone guard
    prog_bar = f",drawbox=x=0:y=ih-6:w='iw*min(1,t/{max(1.0, total_dur):.2f})':h=6:color=0xF2B830@0.88:t=fill" if not is_short else ""
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", str(reel_mp4),
            "-i", str(audio_m4a),
            "-map", "0:v:0", "-map", "1:a:0",
            "-vf", f"{vf_sub}{prog_bar},tpad=stop_mode=clone:stop_duration=3",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-c:a", "copy", "-t", f"{total_dur:.2f}", "-movflags", "+faststart",
            str(out_mp4),
        ],
        check=True,
    )
    for p in norm_clips + [reel_mp4]:
        p.unlink(missing_ok=True)
    return out_mp4, thumb_bg, chapter_timestamps


def generate_empire_thumbnail(
    bg_jpg: Path,
    headline: str,
    out_jpg: Path,
    chart_data: Optional[Dict[str, Any]] = None,
) -> Path:
    """9-12% CTR MagnatesMedia thumbnail: dramatic dark grade + glowing vector stock curve + heavy outlined typography."""
    im = Image.open(bg_jpg).convert("RGB").resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(0.68)
    im = ImageEnhance.Contrast(im).enhance(1.28)
    im = ImageEnhance.Color(im).enhance(1.08)

    clean_hl = (headline or "EMPIRE FALL").upper().strip()
    _ct, _cu, parsed_trend, _pts = _parse_chart_points(chart_data)
    is_crash = bool(_CRASH_TOKEN_RE.search(clean_hl)) or (parsed_trend == "crash" and bool(_pts))
    accent_rgb = CRIMSON_BRIGHT_RGB if is_crash else GOLD_RGB
    edge_glow_rgb = (230, 57, 70) if is_crash else (242, 184, 48)

    # Bottom + directional edge vignette
    ov = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for y in range(720):
        a = int(225 * ((y / 720) ** 1.32))
        od.line([(0, y), (1280, y)], fill=(7, 9, 14, a))
    im = Image.alpha_composite(im.convert("RGBA"), ov)

    # Directional right-side glow matching trend
    rglow = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    ImageDraw.Draw(rglow).ellipse([680, 30, 1420, 560], fill=(*edge_glow_rgb, 95))
    im = Image.alpha_composite(im, rglow.filter(ImageFilter.GaussianBlur(radius=95)))

    # Bold glowing vector stock trend arrow (upper-right focal point for 1s mobile recognition)
    if is_crash:
        arrow_pts = [(700, 130), (835, 200), (925, 165), (1055, 290), (1185, 395)]
    else:
        arrow_pts = [(700, 385), (840, 315), (925, 345), (1060, 215), (1185, 125)]

    ag = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    ImageDraw.Draw(ag).line(arrow_pts, fill=(*accent_rgb, 185), width=26, joint="curve")
    im = Image.alpha_composite(im, ag.filter(ImageFilter.GaussianBlur(radius=12)))

    af = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    ad = ImageDraw.Draw(af)
    ad.line(arrow_pts, fill=(*accent_rgb, 255), width=13, joint="curve")
    ax, ay = arrow_pts[-1]
    px0, py0 = arrow_pts[-2]
    ang = math.atan2(ay - py0, ax - px0)
    hl = 48
    ad.polygon(
        [
            (ax + 16 * math.cos(ang), ay + 16 * math.sin(ang)),
            (ax - hl * math.cos(ang - 0.52), ay - hl * math.sin(ang - 0.52)),
            (ax - hl * math.cos(ang + 0.52), ay - hl * math.sin(ang + 0.52)),
        ],
        fill=(*accent_rgb, 255),
    )
    im = Image.alpha_composite(im, af)

    im_rgb = im.convert("RGB")
    draw = ImageDraw.Draw(im_rgb)

    # Top-left bullion seal pill
    fp_b = _get_font_path(bold=True)
    f_pill = ImageFont.truetype(fp_b, 26) if fp_b else ImageFont.load_default()
    pill = "VALOREM LEDGER  ·  CASE FILE"
    pw = draw.textbbox((0, 0), pill, font=f_pill)[2]
    px = 52
    draw.rounded_rectangle([px - 18, 40, px + pw + 22, 88], radius=10, fill=(7, 9, 14), outline=GOLD_RGB, width=2)
    draw.text((px + 2, 49), pill, font=f_pill, fill=GOLD_RGB)

    # Stacked giant headline with heavy black stroke outline
    words = clean_hl.split()
    if len(words) <= 2:
        line1, line2 = " ".join(words), ""
    else:
        split = max(1, len(words) // 2)
        line1, line2 = " ".join(words[:split]), " ".join(words[split:])

    if line2:
        f1 = _fit_font(draw, line1, 1140, 96, min_size=48, bold=True)
        f2 = _fit_font(draw, line2, 1140, 108, min_size=50, bold=True)
        draw.text((52, 452), line1, font=f1, fill=(248, 250, 252), stroke_width=7, stroke_fill=(0, 0, 0))
        draw.text((52, 562), line2, font=f2, fill=accent_rgb, stroke_width=8, stroke_fill=(0, 0, 0))
    else:
        f1 = _fit_font(draw, line1, 1140, 118, min_size=52, bold=True)
        draw.text((52, 528), line1, font=f1, fill=accent_rgb, stroke_width=8, stroke_fill=(0, 0, 0))

    im_rgb.save(out_jpg, quality=95)
    return out_jpg
