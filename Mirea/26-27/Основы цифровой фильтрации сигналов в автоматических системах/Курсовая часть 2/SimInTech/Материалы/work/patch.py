p='work/gen.py'
s=open(p,encoding='utf8').read().replace("add(S,192,-64,a='[1,1,1,1,1]')","add(S,328,-64)").replace("add(S,-184,264,a='[1,1,1]')","add(S,-184,264)").replace("add(S,304,312,a='[1,1,1]')","add(S,352,312)").replace(" add('В файл',448,168,count=3,filename=names[j]+'.dat',step='[0.0002]')",""" for i in range(3):add('В файл',448,-112+i*248,filename=names[j]+['_x','_y','_w'][i]+'.dat',step='[0.0002]')
 for x,y in [(144,-160),(224,-112),(144,32),(-288,392),(272,272)]:add(S,x,y)""")
s=s.replace('{i+1});','{i+1+sum(t[0]==G for t in blocks[:i])});').replace('wire(k,5+i);wire(5+i,10,i+1)','wire(k,5+i)').replace('  wire(2,13)','''  for h,k,m in [(5,6,28),(28,7,29),(8,9,30),(29,30,10),(20,21,31),(2,31,13),(16,17,32),(32,18,19)]:
   wire(h,m);wire(k,m,2)''').replace(';wire(16+i,19,i+1)','').replace(';wire(20+i,13,2+i)','').replace('wire(k,25,i)','wire(k,25+i,0)').replace('  def wire','  a.append(f\'savestringlisttofile(ll,"{root}\\\\work\\\\ports.txt");\')\n  def wire')
open(p,'w',encoding='utf8').write(s)
