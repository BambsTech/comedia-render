# EP07 v2 voice (serious announcer, no laughing): each line of the new take starts where the same line started in the
# posted take, so the existing cuts still land. A line is sped up (max 1.15x) only if it would overrun the next line.
import subprocess, json
W = json.load(open("v2/take1.json"))
O = [w for s in json.load(open("vo_words.json"))["segments"] for w in s["words"]]
L = [(0,8),(9,13),(14,17),(18,25),(26,28),(29,33),(34,34),(35,38),(39,45),(46,47),(48,49),(50,56),(57,70),(71,71),(72,75)]
END = 31.4
flt, segs = [], []
for i, (w0, w1) in enumerate(L):
    a = max(0.0, W[w0]["start"] - 0.04)
    nxt = W[w1 + 1]["start"] if w1 + 1 < len(W) else W[w1]["end"] + 0.6
    b = min(W[w1]["end"] + 0.15, nxt - 0.03)
    st = 0.0 if i == 0 else O[w0]["start"]
    room = (O[L[i + 1][0]]["start"] if i + 1 < len(L) else END) - st - 0.06
    T = min(1.15, max(1.0, (b - a) / room))
    d = (b - a) / T
    segs.append((round(st, 2), round(st + d, 2), round(T, 3)))
    flt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T},afade=t=out:st={max(0, d - 0.04):.3f}:d=0.04,adelay={int(st*1000)}|{int(st*1000)}[s{i}]")
fc = ";".join(flt) + ";" + "".join(f"[s{i}]" for i in range(len(L))) + f"amix=inputs={len(L)}:normalize=0,atrim=0:{END},loudnorm=I=-14[o]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "v2/take1.mp3", "-filter_complex", fc, "-map", "[o]", "-ar", "44100", "v2/vo_fit.wav"], check=True)
for s in segs: print(s)
