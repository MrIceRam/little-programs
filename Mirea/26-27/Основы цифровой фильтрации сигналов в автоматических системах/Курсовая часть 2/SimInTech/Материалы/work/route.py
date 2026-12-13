p='work/gen.py'
s=open(p,encoding='utf8').read().replace('448,-192+i*248','472,[-264,-112,280][i]').replace('448,-112+i*248','472,[-200,-24,360][i]').replace('add(D,-104,64);add(D,-208,128)','add(D,-208,64);add(D,-104,128)').replace('add(G,-48,456,a=u);add(G,80,520,a=v)','add(G,200,464,a=u);add(G,200,536,a=v)').replace('(-288,392)','(304,504)')
s=s.replace("   a.append(f'ww=", """   x,y=blocks[i][1:3]; x+=16
   X,Y=blocks[k][1:3]; X-=24 if k in (22,23,24) else 16
   if blocks[k][0]==S:Y+=8 if l==2 else -8
   mid=(x+X)//16*8
   mid={3:-256,4:-152,14:-112,15:16,5:-232,6:-16,7:0,8:-40,9:-16,16:-136,17:0,18:152,20:-16,21:128,13:-272,22:-280,25:-280,23:392,26:392,24:408,27:408}.get(k,mid)
   pts=[] if y==Y else [(mid,y),(mid,Y)]
   if k in [22,25]:pts=[(-280,y),(-280,-264),(400,-264),(400,Y)]
   if k==11:pts=[(368,y),(368,16),(-256,16),(-256,Y)]
   if k==13 and i==31:pts=[(376,y),(376,592),(-240,592),(-240,Y)]
   if k==6:pts=[(-168,y),(-168,-128)]
   if k==7:pts=[(-64,y),(-64,-64)]
   if k==8:pts=[(-152,y),(-152,0)]
   if k==17:pts=[(0,y),(0,Y)]
   if k==20:pts=[(0,y),(0,Y)]
   if k==16:pts=[(-136,y),(-136,Y)]
   if k==5:pts=[(-256,y),(-256,Y)]
   if k==29 and i==7:pts=[(120,y),(120,Y)]
   if k==10 and i==30:pts=[(272,y),(272,Y)]
   if k==19 and i==18:pts=[(312,y),(312,Y)]
   a.append(f'ww=""").replace("{l}),0);')","{l}),{len(pts)});')\n   for idx,(px,py) in enumerate(pts):a.append(f'setobjpoint(ww,{idx+1},({px},{py-160}));')")
open(p,'w',encoding='utf8').write(s)
