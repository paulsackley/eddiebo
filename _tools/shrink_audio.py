"""Re-encode MP3s at lower bitrates. Originals are copied to a backup folder first.
Usage: whisper_env/bin/python -I shrink_audio.py <site_audio_dir> <backup_dir>"""
import av, os, sys, shutil, time

SRC, BAK = sys.argv[1], sys.argv[2]
os.makedirs(BAK, exist_ok=True)
# file -> (bitrate, channels)
PLAN = {
    "2008-06_wfmu_fools_paradise_2006-03-25_01.mp3": (64000, 1),    # speech
    "2008-07_wfmu_fools_paradise_2006-03-25_02.mp3": (64000, 1),    # speech
    "2008-05_2005-04-xx_jazzfest.mp3": (128000, 2),                # long live set
    "2009-02_eddie_snooks_1998-10-21_check_your_bucket.mp3": (192000, 2),
    "2008-09_chuck_carbo_fireball_7005.mp3": (192000, 2),
    "2008-04_hook_and_sling.mp3": (192000, 2),
    # 2008-10_sissy_walk_reasons.mp3 is already 170 kbps - left as is
}

for name, (rate, ch) in PLAN.items():
    src = os.path.join(SRC, name)
    bak = os.path.join(BAK, name)
    if not os.path.exists(bak):
        shutil.copy2(src, bak)          # keep the original
    tmp = src + ".tmp.mp3"
    t0 = time.time()
    inp = av.open(bak)
    istream = inp.streams.audio[0]
    out = av.open(tmp, "w", format="mp3")
    layout = "mono" if ch == 1 else "stereo"
    ostream = out.add_stream("libmp3lame", rate=44100, layout=layout)
    ostream.bit_rate = rate
    for k, v in inp.metadata.items():
        out.metadata[k] = v
    resampler = av.AudioResampler(format="s16p", layout=layout, rate=44100)
    for frame in inp.decode(istream):
        for f in resampler.resample(frame):
            for pkt in ostream.encode(f):
                out.mux(pkt)
    for f in resampler.resample(None):
        for pkt in ostream.encode(f):
            out.mux(pkt)
    for pkt in ostream.encode(None):
        out.mux(pkt)
    out.close(); inp.close()
    os.replace(tmp, src)
    print("%-55s %5.1f MB -> %5.1f MB (%d kbps %s) in %ds" % (
        name, os.path.getsize(bak) / 1e6, os.path.getsize(src) / 1e6, rate // 1000, layout, time.time() - t0), flush=True)
print("DONE")
