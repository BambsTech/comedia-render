import subprocess, json
T=1.08
S=[(0.0,2.85,0.0,"Se você começa a bater palma e ninguém acompanha,"),(3.17,5.91,2.4,"a maioria das pessoas transforma em esfregar as mãos."),
(6.36,6.98,5.6,"Isso é um erro."),(7.49,9.70,6.5,"Veja bem, palma não tem volta."),(10.08,11.06,8.4,"São três passos."),
(11.44,13.34,9.2,"Primeiro, continue batendo palma."),(13.75,14.25,10.8,"Devagar."),(14.73,16.93,11.3,"Olhe nos olhos de todo mundo que não bateu."),
(17.51,17.95,13.6,"Segundo,"),(18.38,21.18,14.1,"siga um deles e bata palma pra tudo que ele faz."),(21.52,22.35,17.7,"Estacionando."),
(22.60,23.45,18.7,"Mastigando."),(23.45,24.13,19.6,"Dormindo."),(24.79,25.23,20.3,"Terceiro,"),
(25.68,29.24,20.8,"fique em pé do lado da cama dele de noite e bata uma palma só,"),(29.24,30.16,24.3,"bem no ouvido."),
(30.72,31.12,26.0,"Espere."),(31.67,32.93,27.0,"Ele vai bater palma de volta,"),(33.18,33.94,28.45,"porque…")]
end=0; ins=[]; flt=[]; segs=[]
for i,(a,b,t,txt) in enumerate(S):
    st=0.0 if i==0 else max(t,end+0.06); d=(b-a)/T; end=st+d; segs.append((st,end,txt))
    flt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T},adelay={int(st*1000)}|{int(st*1000)}[s{i}]")
fc=";".join(flt)+";"+"".join(f"[s{i}]" for i in range(len(S)))+f"amix=inputs={len(S)}:normalize=0,atrim=0:29.2,loudnorm=I=-14[o]"
subprocess.run(["ffmpeg","-loglevel","error","-y","-i","vo_jonny_v1.mp3","-filter_complex",fc,"-map","[o]","-ar","44100","vo_jonny_fit.wav"],check=True)
json.dump(segs,open("vo_jonny_fit_segs.json","w"),ensure_ascii=False)
for s in segs: print(round(s[0],2),round(s[1],2),s[2])
