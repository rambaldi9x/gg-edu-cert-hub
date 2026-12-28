# -*- coding: utf-8 -*-
r"""
Synthesizes natural bilingual audio (vi-VN-HoaiMyNeural + en-US-AvaNeural)
with exact per-segment timing, WebVTT subtitles, and native en-US keyword clips.
All temp/cache files live inside D:\UDEMY\GG_CER\.cache\video_build\.
"""
import asyncio
import hashlib
import json
import os
import random
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"D:\UDEMY\GG_CER")
CACHE_DIR = ROOT / ".cache" / "video_build"
TTS_CACHE = CACHE_DIR / "tts_raw"
TRIM_CACHE = CACHE_DIR / "tts_trim"
BEAT_DIR = CACHE_DIR / "beats"
OUT_WEB = ROOT / "assets" / "videos"
KW_DIR = OUT_WEB / "keywords"

for d in (CACHE_DIR, TTS_CACHE, TRIM_CACHE, BEAT_DIR, OUT_WEB, KW_DIR):
    d.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(ROOT / "scripts"))
from lesson_data import BEATS, CHAPTERS, KEYWORDS

VOICE_VI = "en-US-AvaMultilingualNeural"
VOICE_EN = "en-US-AvaNeural"
RATE_VI = "-2%"
RATE_EN = "-6%"


def seg_hash(voice: str, rate: str, text: str) -> str:
    h = hashlib.sha256(f"{voice}|{rate}|{text}".encode("utf-8")).hexdigest()[:16]
    return h


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def synth_gtts_vi(text: str, out_mp3: Path) -> None:
    import urllib.parse
    import urllib.request

    # Split into <=180 char chunks on punctuation/spaces
    chunks = []
    cur = ""
    for word in text.split():
        if len(cur) + len(word) + 1 > 175:
            chunks.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        chunks.append(cur)

    raw_bytes = bytearray()
    for ch in chunks:
        q = urllib.parse.quote(ch)
        url = f"https://translate.google.com/translate_tts?ie=UTF-8&q={q}&tl=vi&client=tw-ob"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        raw_bytes.extend(urllib.request.urlopen(req, timeout=15).read())
    tmp = out_mp3.with_suffix(".tmp.mp3")
    tmp.write_bytes(bytes(raw_bytes))
    tmp.replace(out_mp3)


async def synth_one(text: str, voice: str, rate: str, out_mp3: Path, is_vi: bool = False) -> None:
    if out_mp3.exists() and out_mp3.stat().st_size > 200:
        return
    import edge_tts

    last_err = None
    max_tries = 4
    for attempt in range(1, max_tries + 1):
        try:
            tmp = out_mp3.with_suffix(".tmp.mp3")
            comm = edge_tts.Communicate(text, voice, rate=rate)
            await comm.save(str(tmp))
            if tmp.exists() and tmp.stat().st_size > 200:
                tmp.replace(out_mp3)
                return
            raise RuntimeError("Empty audio file received")
        except Exception as e:
            last_err = e
            wait = min(2.0, 0.5 * attempt) + random.uniform(0.1, 0.3)
            print(f"  [retry {attempt}/{max_tries}] {voice} ({len(text)}ch): {type(e).__name__} -> wait {wait:.1f}s", flush=True)
            await asyncio.sleep(wait)
    if is_vi:
        print(f"  [fallback gTTS vi] ({len(text)}ch)", flush=True)
        synth_gtts_vi(text, out_mp3)
        if out_mp3.exists() and out_mp3.stat().st_size > 200:
            return
    raise RuntimeError(f"Failed TTS after {max_tries} attempts for '{text[:40]}': {last_err}")


def trim_segment(raw_mp3: Path, trim_wav: Path) -> float:
    if not trim_wav.exists() or trim_wav.stat().st_size < 100:
        # Remove leading/trailing dead air carefully while keeping consonant tails intact
        af = (
            "aformat=sample_rates=24000:channel_layouts=mono,"
            "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.025,"
            "areverse,"
            "silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.045,"
            "areverse"
        )
        subprocess.check_call(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(raw_mp3),
                "-af",
                af,
                "-c:a",
                "pcm_s16le",
                str(trim_wav),
            ]
        )
    return ffprobe_duration(trim_wav)


def format_vtt_time(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def build_silence_wav(path: Path, duration: float) -> None:
    if path.exists() and path.stat().st_size > 44:
        return
    subprocess.check_call(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=r=24000:cl=mono",
            "-t",
            f"{duration:.4f}",
            "-c:a",
            "pcm_s16le",
            str(path),
        ]
    )


def concat_wavs(wav_list: list[Path], out_file: Path, codec_args: list[str], normalize: bool = False) -> None:
    list_file = out_file.with_suffix(".concat.txt")
    with open(list_file, "w", encoding="utf-8") as f:
        for p in wav_list:
            esc = str(p).replace("'", "'\\''")
            f.write(f"file '{esc}'\n")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(list_file)]
    if normalize:
        cmd += ["-af", "loudnorm=I=-16:TP=-1.5:LRA=11"]
    cmd += codec_args + [str(out_file)]
    subprocess.check_call(cmd)


async def main() -> None:
    # Small reusable gap clips
    gap_switch = CACHE_DIR / "gap_switch.wav"   # VI <-> EN switch pause (55ms)
    gap_beat = CACHE_DIR / "gap_beat.wav"       # between beats (0.42s)
    gap_chapter = CACHE_DIR / "gap_chapter.wav" # between chapters (0.85s)
    gap_lead = CACHE_DIR / "gap_lead.wav"       # intro lead-in (0.45s)
    gap_tail = CACHE_DIR / "gap_tail.wav"       # outro tail (1.10s)
    build_silence_wav(gap_switch, 0.055)
    build_silence_wav(gap_beat, 0.42)
    build_silence_wav(gap_chapter, 0.85)
    build_silence_wav(gap_lead, 0.45)
    build_silence_wav(gap_tail, 1.10)

    print("=== 1) Synthesizing 26 native en-US keyword glossary clips ===")
    for kw in KEYWORDS:
        out_mp3 = KW_DIR / f"{kw['slug']}.mp3"
        raw_mp3 = TTS_CACHE / f"kw_{seg_hash(VOICE_EN, RATE_EN, kw['speak'])}.mp3"
        await synth_one(kw["speak"], VOICE_EN, RATE_EN, raw_mp3)
        if not out_mp3.exists() or out_mp3.stat().st_size < 200:
            subprocess.check_call(
                [
                    "ffmpeg",
                    "-y",
                    "-v",
                    "error",
                    "-i",
                    str(raw_mp3),
                    "-af",
                    "loudnorm=I=-16:TP=-1.5:LRA=9",
                    "-ar",
                    "24000",
                    "-ac",
                    "1",
                    "-b:a",
                    "64k",
                    str(out_mp3),
                ]
            )
        await asyncio.sleep(0.15)
    print(f"  Keywords ready: {len(KEYWORDS)} clips in {KW_DIR}")

    print("=== 2) Synthesizing bilingual lesson beats ===")
    timeline_beats = []
    master_wavs = [gap_lead]
    cursor = ffprobe_duration(gap_lead)
    prev_ch = None

    for b_idx, beat in enumerate(BEATS):
        ch_idx = beat["chapter_idx"]
        if prev_ch is not None:
            if ch_idx != prev_ch:
                master_wavs.append(gap_chapter)
                cursor += ffprobe_duration(gap_chapter)
            else:
                master_wavs.append(gap_beat)
                cursor += ffprobe_duration(gap_beat)
        prev_ch = ch_idx

        beat_start = cursor
        beat_wavs = []
        seg_records = []
        local_cursor = 0.0

        print(f"  Beat {b_idx+1:02d}/{len(BEATS)} [{beat['id']}] ({len(beat['segs'])} segs)", flush=True)
        for s_idx, seg in enumerate(beat["segs"]):
            lang = seg[0]
            display_txt = seg[1]
            speak_txt = seg[2] if len(seg) >= 3 else display_txt
            voice = VOICE_VI if lang == "vi" else VOICE_EN
            rate = RATE_VI if lang == "vi" else RATE_EN

            sh = seg_hash(voice, rate, speak_txt)
            raw_mp3 = TTS_CACHE / f"{lang}_{sh}.mp3"
            trim_wav = TRIM_CACHE / f"{lang}_{sh}.wav"
            await synth_one(speak_txt, voice, rate, raw_mp3, is_vi=(lang == "vi"))
            dur = trim_segment(raw_mp3, trim_wav)

            if s_idx > 0:
                beat_wavs.append(gap_switch)
                local_cursor += ffprobe_duration(gap_switch)

            s_start = beat_start + local_cursor
            s_end = s_start + dur
            seg_records.append(
                {
                    "lang": lang,
                    "text": display_txt,
                    "speak": speak_txt,
                    "start": round(s_start, 3),
                    "end": round(s_end, 3),
                }
            )
            beat_wavs.append(trim_wav)
            local_cursor += dur
            await asyncio.sleep(0.12)

        beat_wav = BEAT_DIR / f"{beat['id']}.wav"
        # Normalize each beat slightly so VI & EN voices match loudness seamlessly
        concat_wavs(beat_wavs, beat_wav, ["-c:a", "pcm_s16le", "-ar", "24000", "-ac", "1"], normalize=False)
        actual_dur = ffprobe_duration(beat_wav)
        beat_end = beat_start + actual_dur

        timeline_beats.append(
            {
                "id": beat["id"],
                "chapter_idx": ch_idx,
                "scene": beat["scene"],
                "step_index": beat["step_index"],
                "start": round(beat_start, 3),
                "end": round(beat_end, 3),
                "duration": round(actual_dur, 3),
                "segs": seg_records,
                "full_text": " ".join(s["text"] for s in seg_records),
            }
        )
        master_wavs.append(beat_wav)
        cursor = beat_end

    master_wavs.append(gap_tail)
    cursor += ffprobe_duration(gap_tail)

    print("=== 3) Stitching & normalizing master audio track ===")
    master_wav = CACHE_DIR / "master_audio.wav"
    concat_wavs(master_wavs, master_wav, ["-c:a", "pcm_s16le", "-ar", "24000", "-ac", "1"], normalize=True)
    total_dur = ffprobe_duration(master_wav)
    print(f"  Master audio duration: {total_dur:.2f}s ({total_dur/60:.2f} min)")

    # Encode clean AAC preview MP3 for quick listening QA
    master_mp3 = CACHE_DIR / "master_audio.mp3"
    subprocess.check_call(
        ["ffmpeg", "-y", "-v", "error", "-i", str(master_wav), "-b:a", "80k", "-ar", "24000", str(master_mp3)]
    )

    # Build chapter timing ranges
    chapters_out = []
    for idx, ch in enumerate(CHAPTERS):
        ch_beats = [b for b in timeline_beats if b["chapter_idx"] == idx]
        ch_start = 0.0 if idx == 0 else ch_beats[0]["start"] - 0.35
        ch_end = total_dur if idx == len(CHAPTERS) - 1 else ch_beats[-1]["end"] + 0.35
        chapters_out.append(
            {
                **ch,
                "idx": idx,
                "start": round(max(0.0, ch_start), 2),
                "end": round(min(total_dur, ch_end), 2),
                "duration": round(min(total_dur, ch_end) - max(0.0, ch_start), 2),
                "beat_ids": [b["id"] for b in ch_beats],
            }
        )

    # Map beat_id -> start timestamp for glossary jumping
    beat_starts = {b["id"]: b["start"] for b in timeline_beats}
    kw_out = []
    for kw in KEYWORDS:
        kw_out.append(
            {
                **kw,
                "audio": f"./assets/videos/keywords/{kw['slug']}.mp3",
                "time": round(max(0.0, beat_starts.get(kw["beat_id"], 0.0)), 2),
            }
        )

    timeline = {
        "total_duration": round(total_dur, 3),
        "voices": {"vi": VOICE_VI, "en": VOICE_EN},
        "chapters": chapters_out,
        "beats": timeline_beats,
        "keywords": kw_out,
    }
    (CACHE_DIR / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")

    # Export clean WebVTT subtitles (split long beats into comfortable 2-line cues)
    vtt_lines = ["WEBVTT", ""]
    cue_num = 1
    for b in timeline_beats:
        # group segments into readable chunks (~75-110 chars max)
        chunks = []
        cur = []
        cur_len = 0
        for s in b["segs"]:
            txt = s["text"].strip()
            if cur and cur_len + len(txt) + 1 > 92:
                chunks.append(cur)
                cur = [s]
                cur_len = len(txt)
            else:
                cur.append(s)
                cur_len += len(txt) + 1
        if cur:
            chunks.append(cur)
        for ch_segs in chunks:
            t0 = format_vtt_time(ch_segs[0]["start"])
            t1 = format_vtt_time(ch_segs[-1]["end"] + 0.12)
            text_line = " ".join(
                f"<b>{s['text']}</b>" if s["lang"] == "en" else s["text"] for s in ch_segs
            )
            vtt_lines.append(f"{cue_num}")
            vtt_lines.append(f"{t0} --> {t1}")
            vtt_lines.append(text_line)
            vtt_lines.append("")
            cue_num += 1

    (OUT_WEB / "gemini-educator-masterclass.vtt").write_text("\n".join(vtt_lines), encoding="utf-8")
    print(f"  WebVTT written: {cue_num-1} cues")

    # Export public chapters.json for videos.html
    web_meta = {
        "title": "Video Trực Quan: Ôn Thi Gemini Certified Educator (en-US)",
        "subtitle": "Giải thích chi tiết từng bước bằng tiếng Việt · Phát âm chuẩn từ khóa tiếng Anh (en-US)",
        "video": "./assets/videos/gemini-educator-masterclass.mp4",
        "vtt": "./assets/videos/gemini-educator-masterclass.vtt",
        "poster": "./assets/videos/poster.png",
        "total_duration": round(total_dur, 2),
        "voices": {"vi": VOICE_VI, "en": VOICE_EN},
        "chapters": chapters_out,
        "beats": [
            {
                "id": b["id"],
                "chapter_idx": b["chapter_idx"],
                "start": b["start"],
                "end": b["end"],
                "segs": [{"lang": s["lang"], "text": s["text"]} for s in b["segs"]],
            }
            for b in timeline_beats
        ],
        "keywords": kw_out,
    }
    (OUT_WEB / "chapters.json").write_text(json.dumps(web_meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE! Audio + Timeline + VTT + Keywords ready.")


if __name__ == "__main__":
    asyncio.run(main())
