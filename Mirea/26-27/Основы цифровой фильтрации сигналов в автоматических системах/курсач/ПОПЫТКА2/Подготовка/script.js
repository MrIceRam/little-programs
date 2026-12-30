const fs=require("fs"),z=require("zlib")
function replace(src,dest,arr){
 let d=z.inflateSync(fs.readFileSync(src+'.prt'))
 let offset=0
 for(let b of arr){
  let pat=Buffer.from('input u;\r\noutput y;\r\n\r\ny = u;\r\n','utf16le')
  let pos=d.indexOf(pat,offset)
  if(pos<0) throw Error('template missing')
  let sub=Buffer.from(b.trim().replace(/\r?\n/g,'\r\n')+'\r\n','utf16le')
  d.writeUInt32LE(2147483648+sub.length/2,pos-4)
  d=Buffer.concat([d.subarray(0,pos),sub,d.subarray(pos+pat.length)])
  offset=pos+sub.length
 }
 fs.writeFileSync(dest+'.prt',z.deflateSync(d,{level:1}))
}
module.exports=replace
if(require.main==module)replace("block","test",[fs.readFileSync("example.utf","utf8")])
