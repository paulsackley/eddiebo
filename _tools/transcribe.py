"""Transcribe the two WFMU interview parts with Whisper (faster-whisper).
Usage: whisper_env/bin/python -I transcribe.py <out_dir> <mp3> [<mp3> ...]"""
import sys, os, json, time
from faster_whisper import WhisperModel

out_dir = sys.argv[1]
model = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=8)
for mp3 in sys.argv[2:]:
    name = os.path.splitext(os.path.basename(mp3))[0]
    t0 = time.time()
    segments, info = model.transcribe(
        mp3, language="en", beam_size=5, vad_filter=True,
        initial_prompt="Eddie Bo interviewed by Rex Doane on Fool's Paradise, WFMU. "
                       "New Orleans, Professor Longhair, Fats Domino, Ric Records, Joe Ruffino, "
                       "Seven B, Joe Banashak, Scram, Bo-Sound, Hook and Sling, Check Your Bucket.")
    segs = []
    for s in segments:
        segs.append({"start": round(s.start, 1), "end": round(s.end, 1), "text": s.text.strip()})
        print(f"[{name}] {s.start:7.1f}s {s.text.strip()[:70]}", flush=True)
    json.dump(segs, open(os.path.join(out_dir, name + ".json"), "w"), indent=1)
    print(f"DONE {name}: {len(segs)} segments, {info.duration:.0f}s audio in {time.time()-t0:.0f}s", flush=True)
