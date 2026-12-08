# EP10: cut Jonny's take line by line and place each line on the ORIGINAL's beat (the palmas method).
import subprocess, json
T = 1.08
W = json.load(open("vo_jonny_raw.json"))
# (first word idx, last word idx, original beat, text)
L = [(0,6,0.00,"Se você escorrega na frente de alguém,"),(7,13,2.10,"a maioria das pessoas transforma numa dancinha."),
     (14,17,4.50,"Isso é um erro."),(18,25,5.88,"Veja bem, o piso sabe o que fez."),(26,28,8.20,"São três passos."),
     (29,30,9.56,"Primeiro, volte."),(31,33,11.06,"Escorregue de novo."),(34,35,12.10,"Encare ele."),
     (36,39,13.12,"Segundo, fique com ele."),(40,42,15.14,"O dia todo."),(43,44,16.20,"Durma nele."),
     (45,47,17.26,"Sussurre pra ele."),(48,51,18.72,"Terceiro, vem a faxineira."),(52,54,20.38,"Passa o rodo."),
     (55,57,21.30,"Siga a água."),(58,59,22.54,"Pro ralo."),(60,61,23.54,"Pro mar."),(62,67,24.62,"Ele ainda tá lá embaixo, porque…")]
segs, flt, end = [], [], 0.0
for i, (w0, w1, t, txt) in enumerate(L):
    a = max(0.0, W[w0]["start"] - 0.04)
    nxt = W[w1 + 1]["start"] if w1 + 1 < len(W) else W[w1]["end"] + 0.5
    b = min(W[w1]["end"] + 0.15, nxt - 0.03)
    st = 0.0 if i == 0 else max(t, end + 0.06); d = (b - a) / T; end = st + d
    segs.append((round(st, 3), round(end, 3), txt))
    flt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T},afade=t=out:st={max(0,d-0.04):.3f}:d=0.04,adelay={int(st*1000)}|{int(st*1000)}[s{i}]")
TOTAL = round(end + 0.35, 2)
fc = ";".join(flt) + ";" + "".join(f"[s{i}]" for i in range(len(L))) + f"amix=inputs={len(L)}:normalize=0,atrim=0:{TOTAL},loudnorm=I=-14[o]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "vo_jonny_raw.mp3", "-filter_complex", fc, "-map", "[o]", "-ar", "44100", "vo_jonny_fit.wav"], check=True)
json.dump(segs, open("vo_jonny_fit_segs.json", "w"), ensure_ascii=False)
for s in segs: print(s)
print("TOTAL", TOTAL)
