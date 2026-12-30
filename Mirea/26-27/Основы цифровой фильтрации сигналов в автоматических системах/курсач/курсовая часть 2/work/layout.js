const fs=require('fs'),path=require('path')
const root='word_build';
function put(file,data){let f=path.join(root,file);fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f,data)}
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const ns='http://schemas.openxmlformats.org/wordprocessingml/2006/main', rns='http://schemas.openxmlformats.org/officeDocument/2006/relationships',draw='http://schemas.openxmlformats.org/drawingml/2006/main'
const xml='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
let header='xmlns:w="'+ns+'" xmlns:r="'+rns+'" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:a="'+draw+'" xmlns:pic="'+draw.slice(0,-5)+'/picture" xmlns:wp="'+draw.slice(0,-5)+'/wordprocessingDrawing"'
let body='',id=0,rels=[]
const run=(s,size=26,b=false,italic=false,font='Times New Roman')=>'<w:r><w:rPr><w:rFonts w:ascii="'+font+'" w:hAnsi="'+font+'" w:cs="'+font+'"/>'+(b?'<w:b/>':'')+(italic?'<w:i/>':'')+'<w:sz w:val="'+size+'"/><w:lang w:val="ru-RU"/></w:rPr><w:t xml:space="preserve">'+esc(s)+'</w:t></w:r>'
function par(content,align='both',indent=709,line=340,after=65,extra=''){return '<w:p><w:pPr>'+extra+'<w:spacing w:before="0" w:after="'+after+'" w:line="'+line+'" w:lineRule="auto"/><w:ind w:firstLine="'+indent+'"/><w:jc w:val="'+align+'"/></w:pPr>'+content+'</w:p>'}
function p(t){body+=par(run(t))}
function h(t,page=true,sub=false){body+=par(run(t,sub?27:30,true),'left',0,284,125,'<w:pStyle w:val="'+(sub?'Heading2':'Heading1')+'"/><w:keepNext/>'+(page?'<w:pageBreakBefore/>':''))}
function sub(t,page=false){h(t,page,true)}
function eq(t){body+=par(run(t,24,false,false,'Cambria Math'),'center',0,285,100)}
function frac(lhs,num,den){let m=s=>'<m:r><m:rPr><m:sty m:val="p"/></m:rPr><m:t>'+esc(s)+'</m:t></m:r>';body+=par('<m:oMath>'+m(lhs+' = ')+'<m:f><m:num>'+m(num)+'</m:num><m:den>'+m(den)+'</m:den></m:f></m:oMath>','center',0,270,115)}
function cap(t){body+=par(run(t,21,false,true),'center',0,255,140)}
function table(rows,widths){
 let w=widths.map(v=>Math.round(9300*v/100))
 body+='<w:tbl><w:tblPr><w:tblW w:w="9300" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>'+['top','left','bottom','right','insideH','insideV'].map(k=>'<w:'+k+' w:val="single" w:sz="5" w:color="333333"/>').join('')+'</w:tblBorders><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>'+w.map(v=>'<w:gridCol w:w="'+v+'"/>').join('')+'</w:tblGrid>'
 for(let [i,row] of rows.entries()){
 body+='<w:tr><w:trPr><w:cantSplit/><w:trHeight w:val="380"/>'+(i?'':'<w:tblHeader/>')+'</w:trPr>'+row.map((v,j)=>'<w:tc><w:tcPr><w:tcW w:w="'+w[j]+'" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>'+par(run(v,23,!i),'center',0,248,0)+'</w:tc>').join('')+'</w:tr>'}
 body+='</w:tbl>'+par('','left',0,90,25)
}
function img(name,cm,box){
 if(typeof name=='number')name='plot'+name
 let buf=fs.readFileSync(name+'.png'),iw=buf.readUInt32BE(16),ih=buf.readUInt32BE(20)
 let [x,y,X,Y]=box||[0,0,iw,ih],cx=Math.round(cm*360000),cy=Math.round(cx*(Y-y)/(X-x)),n=++id
 put('word/media/'+name+'.png',buf);rels.push(['img'+n,'image','media/'+name+'.png'])
 let crop='<a:srcRect l="'+Math.round(x/iw*1e5)+'" t="'+Math.round(y/ih*1e5)+'" r="'+Math.round((1-X/iw)*1e5)+'" b="'+Math.round((1-Y/ih)*1e5)+'"/>'
 return '<w:r><w:drawing><wp:inline><wp:extent cx="'+cx+'" cy="'+cy+'"/><wp:docPr id="'+n+'" name="SimInTech '+n+'"/><a:graphic><a:graphicData uri="'+draw.slice(0,-5)+'/picture"><pic:pic><pic:nvPicPr><pic:cNvPr id="'+n+'" name="'+name+'.png"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="img'+n+'"/>'+crop+'<a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="'+cx+'" cy="'+cy+'"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>'
}
function fig(names,cm,t,box){body+=par([names].flat().map(x=>img(x,cm,box)).join(run('  ',18)),'center',0,240,55,'<w:keepNext/>');if(t)cap(t)}
function finish(){
 let types={document:'document.main',styles:'styles',header1:'header',footer1:'footer'}
 put('[Content_Types].xml',xml+'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>'+Object.entries(types).map(([k,v])=>'<Override PartName="/word/'+k+'.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.'+v+'+xml"/>').join('')+'</Types>')
 const rr=items=>xml+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'+items.map(([id,type,target])=>'<Relationship Id="'+id+'" Type="'+rns+'/'+type+'" Target="'+target+'"/>').join('')+'</Relationships>'
 put('_rels/.rels',rr([['document','officeDocument','word/document.xml']]))
 put('word/_rels/document.xml.rels',rr([...rels,['styles','styles','styles.xml'],['header','header','header1.xml'],['footer','footer','footer1.xml']]))
 put('word/styles.xml',xml+'<w:styles '+header+'><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="26"/><w:lang w:val="ru-RU"/></w:rPr></w:style>'+[1,2].map(n=>'<w:style w:type="paragraph" w:styleId="Heading'+n+'"><w:name w:val="heading '+n+'"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:outlineLvl w:val="'+(n-1)+'"/></w:pPr></w:style>').join('')+'</w:styles>')
 put('word/header1.xml',xml+'<w:hdr '+header+'>'+par(run('Оськин В. А.     КВБО-11-24                                      Курсовая работа. Часть 2     •     Вариант 19',20),'center',0,240,0)+'</w:hdr>')
 put('word/footer1.xml',xml+'<w:ftr '+header+'>'+par('<w:fldSimple w:instr="PAGE">'+run('1',22)+'</w:fldSimple>','center',0,240,0)+'</w:ftr>')
 put('word/document.xml',xml+'<w:document '+header+'><w:body>'+body+'<w:sectPr><w:headerReference w:type="default" r:id="header"/><w:footerReference w:type="default" r:id="footer"/><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="850" w:bottom="1134" w:left="1701" w:header="530" w:footer="540"/></w:sectPr></w:body></w:document>')
}

