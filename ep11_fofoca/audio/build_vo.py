# EP11 fofoca: Jonny take cut line by line onto the ORIGINAL (DgWiF4CBgbS) beats (the palmas method).
import subprocess, json
T = 1.08
W = json.load(open("vo_jonny_raw.json"))
# (first word idx, last word idx, original beat, text)
L = [(0,9,0.00,"Se você tá falando de alguém e a pessoa entra,"),(10,18,2.78,"a maioria das pessoas tosse e muda de assunto."),
     (19,22,5.28,"Isso é um erro."),(23,29,6.66,"Veja bem, ele ouviu o nome dele."),(30,32,8.66,"São três passos."),
     (33,33,10.28,"Primeiro,"),(34,35,11.04,"não pare."),(36,38,12.36,"Termine a frase."),(39,41,13.58,"Olho no olho."),
     (42,42,15.26,"Segundo,"),(43,45,16.28,"conte o resto."),(46,46,17.54,"Tudinho."),(47,48,18.70,"Com fantoches."),
     (49,49,20.04,"Terceiro,"),(50,54,20.76,"siga ele até em casa."),(55,59,22.18,"Fique do lado da cama."),(60,60,23.38,"Continue."),
     (61,66,24.56,"Ele precisa ouvir o final, porque…")]
segs, flt, end = [], [], 0.0
for i, (w0, w1, t, txt) in enumerate(L):
    a = max(0.0, W[w0]["start"] - 0.04)
    nxt = W[w1 + 1]["start"] if w1 + 1 < len(W) else W[w1]["end"] + 0.5
    b = min(W[w1]["end"] + 0.15, nxt - 0.03)
    st = 0.0 if i == 0 else max(t, end + 0.06); d = (b - a) / T; end = st + d
    segs.append((round(st, 3), round(end, 3), txt))
    flt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T},afade=t=out:st={max(0,d-0.04):.3f}:d=0.04,adelay={int(st*1000)}|{int(st*1000)}[s{i}]")
TOTAL = round(max(end + 0.35, 26.6), 2)
fc = ";".join(flt) + ";" + "".join(f"[s{i}]" for i in range(len(L))) + f"amix=inputs={len(L)}:normalize=0,atrim=0:{TOTAL},loudnorm=I=-14[o]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "vo_jonny_raw.mp3", "-filter_complex", fc, "-map", "[o]", "-ar", "44100", "vo_jonny_fit.wav"], check=True)
json.dump(segs, open("vo_jonny_fit_segs.json", "w"), ensure_ascii=False)
for s in segs: print(s)
print("TOTAL", TOTAL)
