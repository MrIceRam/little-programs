import xml.etree.ElementTree as E, numpy as np
from pathlib import Path as P
def put(o,**kw):
 for k,v in kw.items():
  if o.find(k)!=None:o.find(k).text='`'+str(v)+'`'
def quote(v):return '`'+v+'`'
stage=P('tmp/guiwork');stage.mkdir(exist_ok=True)
for j in range(1,7):
 f=next(P('tmp').glob(f'check{j}_*.xprt'));r=E.parse(f);p=r.find('project')
 put(p,right=1250,bottom=900)
 h=np.load('tmp/gui'+('1' if j<4 else '4')+'.npy');fs=1000 if j<4 else 2000
 u,v=(0,0) if j in (1,4) else map(int,f.stem.split('_')[-2:])
 titles={'PlotH':'АЧХ','Response':'Импульсная характеристика','TimeA':f'Первый сигнал, {u} Гц','TimeB':f'Второй сигнал, {v} Гц','PlotA':f'Спектр первого сигнала, {u} Гц','PlotB':f'Спектр второго сигнала, {v} Гц','PlotIn':'Спектр суммарного сигнала','PlotOut':'Спектр выходного сигнала','Compare':'Входной и выходной сигналы'}
 for o in r.iter('object'):
  k=o.findtext('name').strip('`')
  if k=='FIR':
   v0=o.find('custom_props')[2];put(v0,value='['+','.join('%.16g'%x for x in h)+']');v0.find('textvalue').text=None
  t=o.find('enginedata/plot')
  if t is None:continue
  name=titles[k]+' ('+('ФНЧ' if j<=3 else 'ПФ')+')'
  for a in o.find('visual_props'):
   if a.findtext('name')=='`Caption`':put(a,value=str(j)+' — '+name)
  put(o.find('enginedata'),name=str(j)+' — '+name)
  put(t,title=name,period=0,decimate=0,legend=int(k=='Compare'),fmultiaxis=int(k=='Compare'),left=90,top=120,right=890,bottom=570,visible=0,specaxesshift=0)
  put(t.find('titlefont/value'),height=15)
  X=t.find('bottomaxis');Y=t.find('leftaxis')
  if k.startswith('Plot'):
   put(X,title='Частота, Гц',auto=0,min=0,max=fs//2 if k=='PlotH' else (200 if j<4 else 500))
   put(Y,title='Амплитуда, дБ' if k=='PlotH' else 'Амплитуда',function=10 if k=='PlotH' else 0,auto=1)
  else:
   put(X,title='Время, с',auto=0,min=0 if k=='Response' else .08,max=(.08 if j<4 else .04) if k=='Response' else (.2 if j<4 else .108))
   put(Y,title='Амплитуда',auto=1)
  if k=='Response':put(t.find('series/series'),serclass=1)
  if k=='Compare':
   for l,ser in enumerate(t.find('series')):
    put(ser,title=['Вход с задержкой','Выход КИХ-фильтра'][l],color=[255,16711680][l],axisindex=l,normtypey=1)
   for l,axis in enumerate(t.findall('axes/axes/plotaxis')):put(axis,auto=1,title=['Вход','Выход'][l] if l<2 else '')
 r.write(stage/f.name[5:],encoding='utf-8',xml_declaration=True)

