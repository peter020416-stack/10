from PIL import Image,ImageDraw,ImageFont
S=4;W,H=520,300
Y=(255,211,0,255);K=(18,18,18,255);Wh=(255,255,255,255)
def F(p,s,w):
    f=ImageFont.truetype('font/'+p,int(s*S));f.set_variation_by_axes([w]);return f
def run(d,x,base,parts):
    for t,f,c,g in parts:
        x+=g;d.text((x*S,base*S),t,font=f,fill=c,anchor='ls');x+=f.getlength(t)/S
    return x
def art(k):
    im=Image.new('RGBA',(W*S,H*S),(18,18,18,0));d=ImageDraw.Draw(im)
    R=lambda a,b,c,e,f,r=0:d.rounded_rectangle([a*S,b*S,c*S-1,e*S-1],r*S,fill=f)
    if k=='A': # flush-left black tab, caption typography
        d.rounded_rectangle([-40*S,56*S,352*S,177*S],8*S,fill=K)
        x=run(d,54,120,[('선착순 단 ',F('nsk.ttf',42,600),Wh,0),('10명',F('nsk.ttf',54,700),Y,0)]);print('A',x)
        run(d,55,158,[('10명 차면 바로 마감',F('sans.ttf',23,600),(255,255,255,205),0)])
    if k=='B': # number hero
        d.rounded_rectangle([-40*S,54*S,350*S,179*S],8*S,fill=K)
        x=run(d,50,152,[('10',F('nsk.ttf',98,700),Y,0)]);print('B',x)
        run(d,x+14,109,[('선착순 단',F('sans.ttf',25,600),Wh,0)])
        run(d,x+13,151,[('열 명만',F('nsk.ttf',38,600),Wh,0)])
    if k=='C': # flat yellow tab
        d.rounded_rectangle([-40*S,56*S,352*S,177*S],8*S,fill=Y)
        run(d,55,96,[('선착순 마감',F('sans.ttf',23,700),K,0)])
        x=run(d,53,155,[('단 ',F('nsk.ttf',50,700),K,0),('10명',F('nsk.ttf',62,800),K,0),('만',F('nsk.ttf',50,700),K,2)]);print('C',x)
    return im
if __name__=='__main__':
    out=Image.new('RGB',(720*3,620*3))
    for r,f in enumerate(['f3','f20','f40']):
        for c,k in enumerate('ABC'):
            b=Image.open(f+'.png').convert('RGBA');o=art(k).resize((W,H),Image.LANCZOS)
            b.alpha_composite(o);out.paste(b.crop((0,0,720,620)).convert('RGB'),(720*c,620*r))
    out.save('mock.png')
