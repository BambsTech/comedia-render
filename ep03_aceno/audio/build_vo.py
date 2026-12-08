import subprocess, json
T=1.1
S=[(0.00,1.44,0.0,"Se você acena de volta,"),(1.75,4.37,1.6,"mas a pessoa tava acenando pra quem tá atrás de você,"),
(4.87,7.83,4.3,"a maioria das pessoas finge que tava ajeitando o cabelo."),(8.40,9.00,6.9,"Isso é um erro."),
(9.56,12.05,8.0,"Veja bem, agora você é um mentiroso."),(12.64,13.54,9.8,"São três passos."),
(14.0,16.16,11.0,"Primeiro, nunca pare de acenar."),(16.60,19.56,12.8,"Suba no poste mais perto e acene com os dois braços."),
(20.13,22.41,15.9,"Segundo, siga ele até em casa."),(22.84,25.87,18.9,"Acene por todas as janelas da casa dele ao mesmo tempo."),
(26.56,28.45,22.5,"Terceiro, no casamento dele,"),(28.6,30.70,23.6,"quando o padre perguntar se alguém se opõe,"),
(30.95,32.25,26.1,"levante e acene."),(32.60,34.62,28.15,"Ele finalmente vai acenar de volta,"),(34.80,35.50,30.2,"porque…")]
end=0; ins=[]; flt=[]; segs=[]
for i,(a,b,t,txt) in enumerate(S):
    st=0.0 if i==0 else max(t,end+0.06); d=(b-a)/T; end=st+d; segs.append((st,end,txt))
    flt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T},adelay={int(st*1000)}|{int(st*1000)}[s{i}]")
fc=";".join(flt)+";"+"".join(f"[s{i}]" for i in range(len(S)))+f"amix=inputs={len(S)}:normalize=0,atrim=0:30.8,loudnorm=I=-14[o]"
subprocess.run(["ffmpeg","-loglevel","error","-y","-i","vo_jonny_v1.mp3","-filter_complex",fc,"-map","[o]","-ar","44100","vo_jonny_fit.wav"],check=True)
json.dump(segs,open("vo_jonny_fit_segs.json","w"),ensure_ascii=False)
for s in segs: print(round(s[0],2),round(s[1],2),s[2])
