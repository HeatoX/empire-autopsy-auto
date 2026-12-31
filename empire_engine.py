"""Empire Autopsy (@EmpireAutopsy) — $0 Tier-1 Business, Tech & Corporate Empires Engine.

Architecture:
- Strict 100% American English guard (_is_spanish_leak) blocking any language leakage.
- 4-key Gemini rotation with explicit 45s timeout and 3-model backoff (zero hangs).
- Viral 35-42s Shorts (88-104 words): shock financial hook, Bullion Gold banner, money stat pill & PHASE 1/2/3 milestones.
- 6-7 min Long Documentaries (5 chapters x 190-230 words): Bloomberg-style chapter cards & financial ticker HUD.
- ZERO-LOOP unique HD cinema B-roll from Pexels + optional Pixabay, globally deduplicated & Vision-ranked.
- Wall-Street thriller audio mastering (opening sub-bass braam + dark minor chord pad with tremolo f>=0.12 + sidechain ducking + -14 LUFS).
- High-CTR 1280x720 thumbnails with Bullion Gold (#F2B830) / Crash Crimson (#FF453A) keyword pop.
- ZERO HuggingFace ZeroGPU usage ($0/month).
"""

from __future__ import annotations

import asyncio
import io
import json
import logging
import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import requests
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

logger = logging.getLogger("EmpireAutopsy.Engine")
ROOT = Path(__file__).resolve().parent

GOLD_RGB = (242, 184, 48)       # Bullion Gold #F2B830
CRIMSON_RGB = (230, 57, 70)     # Crash Crimson #E63946
CRIMSON_BRIGHT_RGB = (255, 69, 58)  # Alert Red #FF453A
OBSIDIAN_RGB = (7, 9, 14)       # Deep Obsidian #07090E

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
    r"(?:-\s*\$|\b(?:CRASH|FALL|COLLAPSE|SCAM|FRAUD|LOST|DEAD|BANKRUPT|KILL(?:ED)?|WIPEOUT|MELTDOWN|DESTROY(?:ED)?)\b)",
    re.IGNORECASE,
)


def _is_spanish_leak(text: str) -> bool:
    """Detect Spanish leakage in titles or narrations so @EmpireAutopsy stays 100% English."""
    s = f" {text or ''} "
    hits = _SPANISH_LEAK_RE.findall(s)
    return len(hits) >= 2 or any(ch in s for ch in ("¿", "¡", "ñ", "á", "é", "í", "ó", "ú"))


def _get_font_path(bold: bool = True) -> Optional[str]:
    cands = (
        ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold
        else ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    return next((f for f in cands if Path(f).is_file()), None)


def _fit_font(draw: ImageDraw.ImageDraw, text: str, max_width: int, start_size: int, min_size: int = 26, bold: bool = True) -> ImageFont.FreeTypeFont:
    fp = _get_font_path(bold=bold)
    sz = start_size
    while sz >= min_size:
        f = ImageFont.truetype(fp, sz) if fp else ImageFont.load_default()
        bb = draw.textbbox((0, 0), text, font=f)
        if (bb[2] - bb[0]) <= max_width or not fp:
            return f
        sz -= 2
    return ImageFont.truetype(fp, min_size) if fp else ImageFont.load_default()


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


def generate_long_empire_script(topic: Dict[str, str]) -> Dict[str, Any]:
    gb = _load_growth_directives()
    prompt = f"""You are the lead investigative writer for 'Empire Autopsy' (@EmpireAutopsy), a premier US business documentary channel (style: MagnatesMedia meets ColdFusion & Bloomberg Originals).
CRITICAL LANGUAGE RULE: Output 100% native American English ONLY. NEVER write a single Spanish word even if notes contain Spanish.

Write a high-retention, fact-grounded 6-to-7-minute corporate documentary about:
COMPANY: "{topic.get('company', '')}"
TOPIC: "{topic['title']}"
CORE THESIS: "{topic['hook']}"
{gb}
RULES:
1. COLD OPEN (first 20s): Drop straight into the exact dollar figure, boardroom date, or breaking moment. NO "Hey guys" or "Welcome back".
2. STRUCTURE: Exactly 5 escalating chapters (The Empire, The Fatal Bet, Inside the Collapse, The Hidden Numbers, The Lesson). Each chapter MUST be 190 to 230 words (~1,000-1,150 words total = 6-7 min spoken, razor-tight storytelling, zero fluff).
3. TONE: Sharp, authoritative Wall-Street documentary narrator. Stick strictly to well-known historical facts — do NOT invent fake quotes or fabricate exact financial figures.
4. For EACH chapter include:
   - "chapter_title": short punchy title (max 34 chars, no leading number)
   - "hud_ticker": crisp 2-4 word UPPERCASE financial HUD metric (e.g. "PEAK VALUE: $250B", "DEBT LOAD: $14.8B", "STOCK: -92%")
   - "video_queries": exactly 3 distinct 2-3 word English stock video queries matching that chapter
   - "narration": 190-230 words of crisp spoken English.

Return ONLY valid JSON:
{{
  "youtube_title": "High-CTR English business documentary title (max 72 chars)",
  "thumbnail_headline": "BOLD 2-4 WORD HOOK (e.g. 'LOST $250 BILLION')",
  "description_intro": "2 sharp documentary sentences summarizing the case.",
  "tags": ["15 high-RPM English business/finance/Wall Street SEO tags"],
  "video_queries": ["q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8"],
  "chapters": [
    {{
      "chapter_title": "The Empire",
      "hud_ticker": "PEAK VALUE: $250B",
      "video_queries": ["dark skyscraper night", "wall street skyline", "corporate boardroom glass"],
      "narration": "190-230 words..."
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


def generate_short_empire_script(topic: Dict[str, str]) -> Dict[str, Any]:
    gb = _load_growth_directives()
    prompt = f"""You are the lead viral Short writer for 'Empire Autopsy' (@EmpireAutopsy — US Business, Tech & Corporate Empires, MagnatesMedia meets ColdFusion).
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
   - "case_phases": EXACTLY 3 short uppercase milestones (max 26 chars each, e.g. ["PHASE 1 · PEAK EMPIRE", "PHASE 2 · FATAL BET", "PHASE 3 · TOTAL COLLAPSE"])
5. VISUAL QUERIES: 8 crisp 2-3 word vertical English stock video queries matching each beat.

Return ONLY valid JSON:
{{
  "youtube_title": "Sharp viral English business title (max 56 chars) #Business #Shorts",
  "hook_banner": "3 TO 5 UPPERCASE POWER WORDS",
  "money_stat": "-$250 BILLION",
  "case_phases": ["PHASE 1 · ...", "PHASE 2 · ...", "PHASE 3 · ..."],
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


async def _edge_tts_save(text: str, out_mp3: Path, voice: str, rate: str, pitch: str) -> None:
    import edge_tts
    comm = edge_tts.Communicate(text, voice=voice, rate=rate, pitch=pitch)
    await asyncio.wait_for(comm.save(str(out_mp3)), timeout=180)


def synthesize_empire_voice(text: str, out_mp3: Path, is_short: bool = False) -> Path:
    clean = _clean_tts(text)
    voice = "en-US-AndrewMultilingualNeural" if is_short else "en-US-ChristopherNeural"
    rate = "+3%" if is_short else "-1%"
    pitch = "-2Hz" if is_short else "-3Hz"

    sentences = re.split(r"(?<=[.!?])\s+", clean)
    chunks: List[str] = []
    buf = ""
    for s in sentences:
        if len(buf) + len(s) + 1 > 2000 and buf:
            chunks.append(buf.strip())
            buf = s
        else:
            buf = f"{buf} {s}".strip()
    if buf:
        chunks.append(buf.strip())

    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    parts: List[Path] = []
    for idx, ch in enumerate(chunks, 1):
        p = out_mp3.parent / f"_tts_{idx:02d}.mp3"
        ok = False
        for attempt in range(3):
            try:
                v_use = voice if attempt == 0 else ("en-US-BrianMultilingualNeural" if attempt == 1 else "en-GB-RyanNeural")
                asyncio.run(_edge_tts_save(ch, p, v_use, rate, pitch))
                if p.is_file() and p.stat().st_size > 2000:
                    ok = True
                    break
            except Exception as exc:
                logger.warning("TTS chunk %d attempt %d error: %s", idx, attempt + 1, exc)
                time.sleep(2)
        if not ok:
            raise RuntimeError(f"Edge-TTS failed on chunk {idx}")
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
    return out_mp3


def _probe_duration(p: Path) -> float:
    return float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(p)],
            text=True,
        ).strip()
        or 0.0
    )


def mix_empire_audio(voice_mp3: Path, out_m4a: Path, is_short: bool = False) -> Tuple[Path, float, float]:
    """Wall-Street thriller cinema mix: deep baritone + sub-bass braam + dark minor chord pad (tremolo f>=0.12) + sidechain ducking (-14 LUFS)."""
    v_dur = _probe_duration(voice_mp3)
    total_dur = v_dur + (0.9 if is_short else 2.4)
    fade_out = 1.0 if is_short else 2.5
    fade_st = max(1.0, total_dur - fade_out)
    delay_ms = 60 if is_short else 340

    fc = (
        f"[0:a]aresample=44100,adelay={delay_ms}|{delay_ms},"
        f"highpass=f=65,equalizer=f=120:t=q:w=1.1:g=2.8,equalizer=f=3200:t=q:w=1.3:g=2.2,"
        f"acompressor=threshold=-20dB:ratio=2.6:attack=12:release=180:makeup=1.9,asplit=2[voice][sc];"
        f"sine=frequency=52:sample_rate=44100:duration=0.75,volume=0.25,lowpass=f=130,afade=t=in:st=0:d=0.015,afade=t=out:st=0.09:d=0.65[braam];"
        f"sine=frequency=98:sample_rate=44100:duration={total_dur:.2f},tremolo=f=0.16:d=0.40,volume=0.025,lowpass=f=220,"
        f"afade=t=in:st=0:d=0.6,afade=t=out:st={fade_st:.2f}:d={fade_out}[p1];"
        f"sine=frequency=146.83:sample_rate=44100:duration={total_dur:.2f},tremolo=f=0.13:d=0.45,volume=0.017,lowpass=f=280,"
        f"afade=t=in:st=0:d=0.8,afade=t=out:st={fade_st:.2f}:d={fade_out}[p2];"
        f"sine=frequency=233.08:sample_rate=44100:duration={total_dur:.2f},tremolo=f=0.12:d=0.52,volume=0.011,lowpass=f=360,"
        f"afade=t=in:st=0:d=1.2,afade=t=out:st={fade_st:.2f}:d={fade_out}[p3];"
        f"anoisesrc=color=pink:amplitude=0.015:sample_rate=44100:duration={total_dur:.2f},"
        f"bandpass=f=480:width_type=h:w=320,afade=t=in:st=0:d=0.9,afade=t=out:st={fade_st:.2f}:d={fade_out}[air];"
        f"[p1][p2][p3][air]amix=inputs=4:normalize=0[bed_raw];"
        f"[bed_raw][sc]sidechaincompress=threshold=0.028:ratio=3.6:attack=24:release=360:makeup=1.0[bed_duck];"
        f"[voice][braam][bed_duck]amix=inputs=3:duration=first:dropout_transition=2:normalize=0,"
        f"loudnorm=I=-14:TP=-1.2:LRA=8[aout]"
    )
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
) -> Path:
    """Pro 1080x1920 Shorts ASS: BrandTag + Bullion Gold HookBanner + Crimson/Gold StatPill + PHASE 1/2/3 + word-pop EmpCap."""
    words = _clean_tts(text).split()
    if not words:
        return out_ass

    groups: List[List[str]] = []
    i = 0
    while i < len(words):
        chunk = words[i : i + 3]
        if len(chunk) == 3 and sum(len(w) for w in chunk) > 19:
            chunk = words[i : i + 2]
        groups.append(chunk)
        i += len(chunk)

    def _w_weight(w: str) -> float:
        return max(2.5, len(w) + (5.2 if w.endswith((".", "!", "?")) else 0.0) + (2.3 if w.endswith((",", ";", "—")) else 0.0))

    total_w = float(sum(_w_weight(w) for g in groups for w in g)) or 1.0
    usable = max(3.0, voice_dur - 0.12)

    is_crash = bool(_CRASH_TOKEN_RE.search(money_stat or ""))
    # ASS colors are &HAABBGGRR: Gold #F2B830 -> &H0030B8F2, Crimson #E63946 -> &H004639E6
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
        "Style: EmpCap,DejaVu Sans,68,&H00FFFFFF,&H00FFFFFF,&H000E0907,&H9A000000,-1,0,0,0,100,100,1.4,0,1,5.2,3,5,70,70,0,1\n"
        "Style: HookBanner,DejaVu Sans,52,&H0030B8F2,&H0030B8F2,&H000E0907,&HD80E0907,-1,0,0,0,100,100,2.2,0,3,12,0,8,60,60,340,1\n"
        f"Style: StatPill,DejaVu Sans,46,&H00FFFFFF,&H00FFFFFF,{stat_outline},&HD80E0907,-1,0,0,0,100,100,2.0,0,3,11,0,8,60,60,345,1\n"
        "Style: PhasePill,DejaVu Sans,37,&H0030B8F2,&H0030B8F2,&H000E0907,&HDA0E0907,-1,0,0,0,100,100,1.8,0,3,10,0,8,60,60,345,1\n"
        "Style: BrandTag,DejaVu Sans,26,&H00C8E8FF,&H00C8E8FF,&H000E0907,&H80000000,-1,0,0,0,100,100,4.2,0,1,2.2,1,8,60,60,268,1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )

    events: List[str] = [f"Dialogue: 1,0:00:00.00,{_ass_ts(voice_dur + 0.9)},BrandTag,,0,0,0,,EMPIRE AUTOPSY  ·  CASE FILE"]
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
        events.append(
            f"Dialogue: 2,0:00:02.45,{_ass_ts(stat_end)},StatPill,,0,0,0,,"
            f"{{\\fad(160,220)}}{clean_stat}"
        )

    if phases:
        ph_start = stat_end if clean_stat else 2.6
        rem = max(3.0, voice_dur - ph_start - 0.6)
        slot = rem / len(phases)
        for idx, ph_txt in enumerate(phases):
            t0 = ph_start + idx * slot
            t1 = min(voice_dur + 0.4, t0 + slot - 0.12)
            label = ph_txt if ph_txt.startswith("PHASE") else f"PHASE {idx+1} · {ph_txt}"
            events.append(
                f"Dialogue: 2,{_ass_ts(t0)},{_ass_ts(t1)},PhasePill,,0,0,0,,"
                f"{{\\fad(150,200)}}{label}"
            )

    cur = 0.06
    for g in groups:
        g_durs = [usable * (_w_weight(w) / total_w) for w in g]
        for active_idx, w_dur in enumerate(g_durs):
            st = cur
            en = cur + max(0.13, w_dur)
            rendered = []
            for j, w in enumerate(g):
                uw = _esc_ass(w.upper())
                if j == active_idx:
                    rendered.append(f"{{\\c&H0030B8F2&\\fscx108\\fscy108}}{uw}{{\\c&H00FFFFFF&\\fscx100\\fscy100}}")
                else:
                    rendered.append(uw)
            events.append(f"Dialogue: 3,{_ass_ts(st)},{_ass_ts(en)},EmpCap,,0,0,0,,{' '.join(rendered)}")
            cur = en

    out_ass.write_text(header + "\n".join(events) + "\n", encoding="utf-8")
    return out_ass


def build_synced_srt(text: str, voice_dur: float, out_srt: Path, words_per_line: int = 7) -> Path:
    words = _clean_tts(text).split()
    lines = [" ".join(words[i : i + words_per_line]) for i in range(0, len(words), words_per_line)]
    if not lines:
        return out_srt
    weights = [max(5, len(ln) + ln.count(".") * 6 + ln.count(",") * 3) for ln in lines]
    total_w = float(sum(weights))
    usable = max(3.0, voice_dur - 0.3)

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

    cur = 0.34
    blocks = []
    for i, (ln, w) in enumerate(zip(lines, weights), 1):
        dt = usable * (w / total_w)
        blocks.append(f"{i}\n{_ts(cur)} --> {_ts(cur + max(0.45, dt - 0.04))}\n{ln}\n")
        cur += dt
    out_srt.write_text("\n".join(blocks), encoding="utf-8")
    return out_srt


def _vision_rank_candidates(cands: List[Dict[str, Any]], query: str) -> List[Dict[str, Any]]:
    """Rank up to 4 stock thumbnails in 1 batched Gemini Vision call (dark Wall-Street documentary aesthetic)."""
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
        f"You are a senior film editor for 'Empire Autopsy' (dark, cinematic US business documentary in the style of Bloomberg Originals and MagnatesMedia). "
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
            # Prefer matching orientation loosely (crop handles slight variance)
            if width > height and bh > bw * 1.1:
                continue
            thumb = ""
            if h.get("picture_id"):
                thumb = f"https://i.vimeocdn.com/video/{h['picture_id']}_640x360.jpg"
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
    """Fetch strictly UNIQUE, Vision-ranked HD clips from Pexels (+ Pixabay if key present) with ZERO loops."""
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
                    logger.info("Empire HD unique clip %d/%d ready (%s | q='%s')", len(clips), count, dst.name, q)
                else:
                    dst.unlink(missing_ok=True)
            except Exception as exc:
                dst.unlink(missing_ok=True)
                logger.warning("Download skipped (%s): %s", uid, str(exc)[:70])
    return clips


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
    f_t = _fit_font(d, tt, width - 220, 74, min_size=38, bold=True)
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
        ft = "EMPIRE AUTOPSY  ·  CORPORATE DOCUMENTARY"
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


def render_empire_video(
    clips: List[Path],
    audio_m4a: Path,
    total_dur: float,
    out_mp4: Path,
    srt_path: Path,
    width: int = 1920,
    height: int = 1080,
    chapters: Optional[List[Dict[str, Any]]] = None,
) -> Tuple[Path, Path]:
    """ZERO-LOOP cinema renderer: every unique clip plays once + Bloomberg chapter cards & HUD on Longs."""
    if not clips:
        raise RuntimeError("No HD stock clips downloaded.")

    work = out_mp4.parent / "_cinema"
    work.mkdir(parents=True, exist_ok=True)
    is_short = height > width
    fps = 30 if is_short else 24
    fd = 0.18 if is_short else 0.30

    ch_list = (chapters or []) if not is_short else []
    card_dur = 2.8 if ch_list else 0.0
    cards_total = len(ch_list) * card_dur
    body_dur = max(float(len(clips)) * 2.0, total_dur - cards_total)
    clip_dur = max(2.2 if is_short else 4.5, body_dur / len(clips))

    ch_insert: Dict[int, Tuple[int, Dict[str, Any]]] = {}
    if ch_list:
        step = max(1, len(clips) // len(ch_list))
        for ci, ch in enumerate(ch_list):
            ch_insert[min(len(clips) - 1, ci * step)] = (ci + 1, ch)

    norm_clips: List[Path] = []
    for idx, src in enumerate(clips):
        if idx in ch_insert:
            pnum, ch = ch_insert[idx]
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

        dst = work / f"seg_{idx:02d}.mp4"
        hud_png = None
        if idx in ch_insert:
            hud_png = _render_hud_pill_png(ch_insert[idx][1].get("hud_ticker", ""), work / f"hud_{idx:02d}.png", width, height)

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

    thumb_bg = work / "thumb_bg.jpg"
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.2", "-i", str(clips[0]), "-vframes", "1", "-q:v", "2", str(thumb_bg)],
        check=True,
    )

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

    # NO -stream_loop on reel_base.mp4: every clip plays ONCE (tpad safety only if <3s short)
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", str(reel_mp4),
            "-i", str(audio_m4a),
            "-map", "0:v:0", "-map", "1:a:0",
            "-vf", f"{vf_sub},tpad=stop_mode=clone:stop_duration=3",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-c:a", "copy", "-t", f"{total_dur:.2f}", "-movflags", "+faststart",
            str(out_mp4),
        ],
        check=True,
    )
    for p in norm_clips + [reel_mp4]:
        p.unlink(missing_ok=True)
    return out_mp4, thumb_bg


def generate_empire_thumbnail(bg_jpg: Path, headline: str, out_jpg: Path) -> Path:
    """High-CTR 1280x720 thumbnail with auto-fit stacked headline & Bullion Gold (#F2B830) / Crash Crimson (#FF453A) pop."""
    im = Image.open(bg_jpg).convert("RGB").resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(0.72)
    im = ImageEnhance.Contrast(im).enhance(1.24)
    im = ImageEnhance.Color(im).enhance(1.10)

    ov = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for y in range(720):
        a = int(218 * ((y / 720) ** 1.38))
        od.line([(0, y), (1280, y)], fill=(7, 9, 14, a))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    draw = ImageDraw.Draw(im)

    fp_b = _get_font_path(bold=True)
    f_pill = ImageFont.truetype(fp_b, 26) if fp_b else ImageFont.load_default()
    pill = "EMPIRE AUTOPSY  ·  CASE FILE"
    pw = draw.textbbox((0, 0), pill, font=f_pill)[2]
    px = 52
    draw.rounded_rectangle([px - 18, 40, px + pw + 22, 88], radius=10, fill=(7, 9, 14), outline=GOLD_RGB, width=2)
    draw.text((px + 2, 49), pill, font=f_pill, fill=GOLD_RGB)

    clean_hl = (headline or "EMPIRE FALL").upper().strip()
    accent_rgb = CRIMSON_BRIGHT_RGB if _CRASH_TOKEN_RE.search(clean_hl) else GOLD_RGB
    words = clean_hl.split()
    if len(words) <= 2:
        line1, line2 = " ".join(words), ""
    else:
        split = max(1, len(words) // 2)
        line1, line2 = " ".join(words[:split]), " ".join(words[split:])

    if line2:
        f1 = _fit_font(draw, line1, 1160, 92, min_size=46, bold=True)
        f2 = _fit_font(draw, line2, 1160, 98, min_size=46, bold=True)
        draw.text((58, 466), line1, font=f1, fill=(0, 0, 0))
        draw.text((52, 460), line1, font=f1, fill=(248, 250, 252))
        draw.text((58, 574), line2, font=f2, fill=(0, 0, 0))
        draw.text((52, 568), line2, font=f2, fill=accent_rgb)
    else:
        f1 = _fit_font(draw, line1, 1160, 108, min_size=50, bold=True)
        draw.text((58, 546), line1, font=f1, fill=(0, 0, 0))
        draw.text((52, 540), line1, font=f1, fill=accent_rgb)

    im.save(out_jpg, quality=95)
    return out_jpg
