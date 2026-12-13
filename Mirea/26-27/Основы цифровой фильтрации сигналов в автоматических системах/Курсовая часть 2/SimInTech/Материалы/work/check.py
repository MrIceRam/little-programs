import pypdfium2 as pdf
from PIL import Image
d=pdf.PdfDocument('Report19.pdf')
im=Image.new('RGB',(800,284*((len(d)+3)//4)),'#aaa')
for i,page in enumerate(d):
 t=page.get_textpage().get_text_range()
 print(i,len(t),t[:22])
 im.paste(page.render(scale=.33).to_pil(),(200*(i%4),284*(i//4)))
im.save('work/pages.jpg')
