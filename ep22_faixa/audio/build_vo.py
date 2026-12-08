import subprocess, json
S = [(0.0, 7.5, 0.0, 1.14), (7.72, 8.3, 6.60), (8.5, 10.98, 8.26), (11.2, 12.4, 10.66), (12.55, 13.8, 12.24),
     (14.1, 15.05, 13.80), (15.4, 16.25, 14.90), (16.65, 18.5, 16.52), (18.68, 19.45, 18.82), (19.66, 20.65, 20.12),
     (21.0, 23.3, 21.70), (23.52, 24.7, 23.74), (24.84, 25.5, 25.60), (25.7, 28.0, 26.44)]
END = 28.65
W = [w for s in json.load(open("vo_words_raw.json"))["segments"] for w in s["words"]]
end = 0; flt = []; out = []
for i, s in enumerate(S):
    a, b, t = s[:3]; T = s[3] if len(s) > 3 else 1.0
    st = 0.0 if i == 0 else max(t, end + 0.06); end = st + (b - a) / T
    flt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T},adelay={int(st*1000)}|{int(st*1000)}[s{i}]")
    for w in W:
        if a - 0.05 <= w["start"] < b:
            out.append(dict(start=round(st + (w["start"] - a) / T, 3), end=round(st + (w["end"] - a) / T, 3), word=w["word"]))
    print(round(st, 2), round(end, 2))
fc = ";".join(flt) + ";" + "".join(f"[s{i}]" for i in range(len(S))) + f"amix=inputs={len(S)}:normalize=0,apad,atrim=0:{END},loudnorm=I=-14[o]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "take1.mp3", "-filter_complex", fc, "-map", "[o]", "-ar", "44100", "vo_jonny_fit.wav"], check=True)
json.dump({"segments": [{"words": out}]}, open("vo_words.json", "w"), ensure_ascii=False)
print(len(out), "words")
