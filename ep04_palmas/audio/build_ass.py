import json,re
segs=json.load(open("vo_jonny_fit_segs.json"))
def ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
L=["[Script Info]","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginV",
"Style: C,Arial Black,110,&H00FFFFFF,&H00000000,&H80000000,1,1,7,3,5,0","","[Events]","Format: Layer, Start, End, Style, Text"]
def hl(c):
    w=c.split(); k=max(range(len(w)),key=lambda i:len(w[i]))
    w[k]='{\\c&H00D7FF&}'+w[k]+'{\\c&HFFFFFF&}'; return ' '.join(w)
for st,en,txt in segs:
    w=txt.split(); ch=[]; i=0
    while i<len(w):
        n=3 if len(" ".join(w[i:i+3]))<=16 else 2
        ch.append(" ".join(w[i:i+n])); i+=n
    tot=sum(len(c) for c in ch); t=st
    for c in ch:
        d=(en-st)*len(c)/tot
        L.append(f"Dialogue: 0,{ts(t)},{ts(min(t+d,29.2))},C,{{\\pos(540,1050)\\fscx70\\fscy70\\t(0,90,\\fscx108\\fscy108)\\t(90,160,\\fscx100\\fscy100)}}{hl(c.lower().rstrip(',.'))}")
        t+=d
open("../captions_ptbr.ass","w").write("\n".join(L)); print(len(L)-10,"caption chunks")
