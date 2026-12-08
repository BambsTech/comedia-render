import json
r=json.load(open("vo_words.json")); W=[w for s in r["segments"] for w in s["words"]]
END=25.80
def ts(t): return f"0:{int(t//60):02d}:{t%60:05.2f}"
L=["[Script Info]","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginV",
"Style: C,Arial Black,110,&H00FFFFFF,&H00000000,&H80000000,1,1,7,3,5,0","","[Events]","Format: Layer, Start, End, Style, Text"]
KEY={"peida","supino","academia","maioria","tosse","erro","cheiro","três","3","passos","primeiro","repetição","grite","alto","segundo","aparelhos","agachamento","esteira","terceiro","personal","parabéns","vela","volta","porque"}
ch=[];cur=[]
for w in W:
    cur.append(w); t=w["word"].strip()
    if len(cur)==3 or t[-1:] in ",.!?" or t.lower() in ("alto","grite","supino","ouve","tosse","passos","repetição","aparelhos","agachamento","esteira","personal","parabéns","vela") or (len(cur)==2 and len(" ".join(x["word"].strip() for x in cur))>12):
        ch.append(cur); cur=[]
if cur: ch.append(cur)
for i,c in enumerate(ch):
    st=c[0]["start"]; en=ch[i+1][0]["start"] if i+1<len(ch) else END
    ws=[x["word"].strip().lower().rstrip(",.!") for x in c]; ws=["três" if x=="3" else x for x in ws]
    k=[j for j,x in enumerate(ws) if x in KEY or x+"..." in KEY]; k=k[0] if k else max(range(len(ws)),key=lambda j:len(ws[j]))
    ws[k]='{\\c&H00D7FF&}'+ws[k]+'{\\c&HFFFFFF&}'
    L.append(f"Dialogue: 0,{ts(st)},{ts(en)},C,{{\\pos(540,1050)\\fscx70\\fscy70\\t(0,90,\\fscx108\\fscy108)\\t(90,160,\\fscx100\\fscy100)}}{' '.join(ws)}")
open("../captions_ptbr.ass","w").write("\n".join(L)); print(len(ch),"chunks")
