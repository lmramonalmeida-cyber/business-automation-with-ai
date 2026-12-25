import os,subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs("out",exist_ok=True)
V=[(0,1.5,"in",12.0),(1.5,3.2,"in",26.2),(3.2,5.7,"in",16.05),(5.7,7.4,"out",4.6),(7.4,9.9,"in",28.4),(9.9,10.85,"in",5.0),(10.85,11.62,"in",27.0),(11.62,12.4,"in",10.4),(12.4,14.75,"in",13.1),(14.75,17.3,"out",5.8),(17.3,20.5,"out",1.0),(20.5,22.7,"in",6.6),(22.7,24.2,"in",10.4),(24.2,25.7,"out",12.2),(25.7,27.65,"in",0.0),(27.65,30.0,"out",13.6)]
C=[(0,1.5,"BUYING IMPACT|*WINDOWS?"),(1.6,3.15,"DON'T JUST LOOK|AT THE *GLASS"),(3.28,4.5,"SEE WHERE|THIS *HAND IS?"),(4.56,5.7,"THAT'S THE *FRAME"),(5.76,7.4,"IT *HOLDS|THE GLASS"),(7.44,8.45,"AND THE FRAME"),(8.48,9.85,"HAS TO BE *ANCHORED|TO THE WALL"),(9.92,10.85,"IN A *HURRICANE"),(10.88,11.62,"THE *GLASS"),(11.64,12.4,"THE *FRAME"),(12.44,13.25,"THE *ANCHORS"),(13.28,14.75,"ALL WORK|*TOGETHER"),(14.8,15.58,"ONE *WEAK PART"),(15.6,17.28,"CAN LET THE WHOLE|WINDOW *DOWN"),(17.32,18.48,"BEFORE YOU *BUY"),(18.52,20.5,"ASK YOUR CONTRACTOR|*TWO *THINGS"),(20.56,22.7,"1. IS THIS WINDOW|*APPROVED FOR MY AREA?"),(22.8,24.28,"2. CAN YOU SHOW ME|THE *DRAWING"),(24.32,25.7,"FOR HOW IT GETS|*ANCHORED?"),(25.76,27.62,"WHAT'S *HOLDING|YOUR WINDOWS IN?"),(27.68,30.0,"TELL US IN|THE *COMMENTS")]
t=lambda x:f"0:00:{x:05.2f}";fc=[];ev=[]
for i,(a,b,s,st) in enumerate(V):
    d=round(b*30)/30-round(a*30)/30;z=f"(1+0.05*t/{d})"
    fc.append(f"[{0 if s=='in' else 1}:v]trim={st}:{st+d+.1},setpts=PTS-STARTPTS,fps=30,trim=end_frame={round(d*30)},scale=1080:1920:flags=bicubic,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.08,scale=w='2*trunc(540*{z})':h='2*trunc(960*{z})':eval=frame,crop=1080:1920,setsar=1[v{i}]")
for a,b,w in C:
    L=["" .join(("{\\1c&H00D7FF&}" if x[0]=="*" else "{\\1c&HFFFFFF&}")+x.lstrip("*")+" " for x in l.split()).strip() for l in w.split("|")]
    ev.append(f"Dialogue: 0,{t(a)},{t(b)},C,,0,0,0,,{{\\fscx88\\fscy88\\t(0,80,\\fscx104\\fscy104)\\t(80,150,\\fscx100\\fscy100)}}"+"\\N".join(L))
head=open("style.ass").read().split("[Events]")[0].replace("ExtraBold,98","ExtraBold,88")
open("c4.ass","w").write(head+"[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"+"\n".join(ev))
f=";".join(fc)+";"+"".join(f"[v{i}]" for i in range(len(V)))+f"concat=n={len(V)}:v=1:a=0,drawbox=x=0:y=0:w=iw:h=ih:color=black@0.5:t=fill:enable='gte(t,27.65)',ass=c4.ass[x];[2:v]scale=560:-1[l];[x][l]overlay=(W-w)/2:1160:enable='gte(t,27.65)'[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i","in.mp4","-i","out.mp4","-i","../kit/logo_white.png","-i","mix.wav","-filter_complex",f,"-map","[o]","-map","3:a","-t","30","-c:v","libx264","-b:v","1500k","-maxrate","2600k","-bufsize","4000k","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart","out/REEL-2812-v5.mp4"],check=True)
