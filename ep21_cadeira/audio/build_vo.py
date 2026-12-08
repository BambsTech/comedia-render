# Place each line of Jonny's take on the original reel's beats (ref line starts), write mapped word timings.
import subprocess, json
S = [(0.0, 4.31, 0.0), (4.71, 7.34, 4.34), (7.81, 8.15, 7.0), (8.56, 10.82, 8.52), (11.08, 11.99, 10.80),
     (12.36, 13.78, 12.28), (14.09, 15.48, 14.04), (15.89, 17.50, 16.46), (17.77, 19.12, 18.12),
     (19.59, 21.76, 20.76, 1.06), (22.08, 24.54, 22.56, 1.06), (24.98, 26.75, 25.40, 1.06)]
END = 27.1
W = [w for s in json.load(open("vo_words_raw.json"))["segments"] for w in s["words"] if w["start"] >= 4.6]
head = [(0.0, 0.16, "Se"), (0.16, 0.36, "você"), (0.36, 0.62, "faz"), (0.62, 0.78, "a"), (0.78, 1.08, "cadeira"), (1.08, 1.54, "ranger"),
        (1.54, 1.7, "numa"), (1.7, 2.08, "sala"), (2.08, 2.28, "em"), (2.28, 2.7, "silêncio"), (2.7, 2.8, "e"), (2.8, 3.32, "parece"),
        (3.32, 3.58, "que"), (3.58, 3.74, "você"), (3.74, 4.28, "peidou,")]
W = [dict(start=a, end=b, word=" " + t) for a, b, t in head] + W
end = 0; flt = []; segs = []; out = []
for i, s in enumerate(S):
    a, b, t = s[:3]; T = s[3] if len(s) > 3 else 1.0
    st = 0.0 if i == 0 else max(t, end + 0.06); end = st + (b - a) / T; segs.append((st, end))
    flt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T},adelay={int(st*1000)}|{int(st*1000)}[s{i}]")
    for w in W:
        if a - 0.2 <= w["start"] < b:
            out.append(dict(start=round(st + (w["start"] - a) / T, 3), end=round(st + (w["end"] - a) / T, 3), word=w["word"]))
fc = ";".join(flt) + ";" + "".join(f"[s{i}]" for i in range(len(S))) + f"amix=inputs={len(S)}:normalize=0,apad,atrim=0:{END},loudnorm=I=-14[o]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "take1.mp3", "-filter_complex", fc, "-map", "[o]", "-ar", "44100", "vo_jonny_fit.wav"], check=True)
json.dump({"segments": [{"words": out}]}, open("vo_words.json", "w"), ensure_ascii=False)
for s in segs: print(round(s[0], 2), round(s[1], 2))
