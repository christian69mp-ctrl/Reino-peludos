from PIL import Image, ImageDraw, ImageFont
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FS='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
F=lambda p,s: ImageFont.truetype(p,s)
RED=(229,36,59); YEL=(255,197,61); W=(255,255,255)
def shade(im,y0,y1):
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for y in range(y0,y1):
        d.line([(0,y),(im.size[0],y)],fill=(0,0,0,int(215*(y-y0)/(y1-y0))))
    return Image.alpha_composite(im,ov)
def make(src,lines,sub,out):
    im=Image.open(src).convert('RGBA').resize((1080,1350)); im=shade(im,560,1180)
    d=ImageDraw.Draw(im); y=790; f=F(FB,90)
    for parts in lines:
        x=55
        for txt,red in parts:
            w=d.textlength(txt,font=f)
            if red: d.rounded_rectangle([x-8,y+6,x+w+8,y+104],radius=12,fill=RED); d.text((x,y),txt,font=f,fill=W)
            else: d.text((x,y),txt,font=f,fill=W,stroke_width=6,stroke_fill=(0,0,0))
            x+=w+22
        y+=110
    d.text((58,y+8),sub,font=F(FS,48),fill=YEL,stroke_width=4,stroke_fill=(0,0,0))
    lab='Imagen creada con IA · +18'; fl=F(FS,34); w=d.textlength(lab,font=fl)
    d.rounded_rectangle([30,28,30+w+40,92],radius=32,fill=(12,10,15,200)); d.text((50,38),lab,font=fl,fill=W)
    im.convert('RGB').save(out,quality=92)
make('f3.jpg',[[('¿Quién',False),('hay',False)],[('al otro',False),('lado?',True)]],'Nunca lo sabes hasta que giras','foto_3_instagram_portada.jpg')
make('f4.jpg',[[('TÚ',True),('DECIDES',False)]],'¿Te quedas o giras?','foto_4_instagram_portada.jpg')
make('f5.jpg',[[('¿Te',False),('quedas',False)],[('o',False),('giras?',True)]],'Un clic y alguien nuevo','foto_5_instagram_portada.jpg')
