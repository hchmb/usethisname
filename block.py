# draws block.svg: the round logo + "use this name" / "before they do", same visible width, as outlines
import re,io,sys,uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
R=sys.argv[1]  # the repo folder. Needs: pip install uharfbuzz fonttools brotli
f=TTFont(R+'/fonts/outfit.woff2');f.flavor=None
print('axes','fvar' in f, 'glyphs',len(f.getGlyphOrder()))
b=io.BytesIO();f.save(b);face=hb.Face(b.getvalue());font=hb.Font(face);gs=f.getGlyphSet();U=f['head'].unitsPerEm
TR=-.2/16.9*U   # the letter spacing of today
def line(t):
    q=hb.Buffer();q.add_str(t);q.guess_segment_properties();hb.shape(font,q);x=0;o=[]
    for i,p in zip(q.glyph_infos,q.glyph_positions): o.append((f.getGlyphName(i.codepoint),x+p.x_offset));x+=p.x_advance+TR
    B=BoundsPen(gs)
    for g,dx in o: gs[g].draw(TransformPen(B,(1,0,0,1,dx,0)))
    return o,B.bounds
S=16.9*10/U     # 10 units = 1 px
def draw(o,s,ox,oy):
    p=SVGPathPen(gs,ntos=lambda v:('%.2f'%v).rstrip('0').rstrip('.'))
    for g,dx in o: gs[g].draw(TransformPen(p,(s,0,0,-s,ox+dx*s,oy)))
    return p.getCommands()
o1,b1=line('use this name');o2,b2=line('before they do')
W=(b1[2]-b1[0])*S;s2=W/(b2[2]-b2[0]);GAP=27
top1=b1[3]*S;base1=top1;top2=base1-min(0,b1[1])*S+GAP;base2=top2+b2[3]*s2;H=base2-b2[1]*s2
m=open(R+'/mark.svg').read();mk=re.search(r'<path fill="#FF7F66".*?/>\s*<path fill="#FFF1DC".*?/>',m,re.S).group(0)
G=80;k=H/76;X=H+G
print('font 2 =%.1f%% of font 1'%(s2/S*100),'W',W/10,'H',H/10,'total',(X+W)/10)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {X+W:.1f} {H:.1f}"><g transform="scale({k:.5f}) translate(-12 -12)">{mk}</g><path fill="#FFF1DC" d="{draw(o1,S,X-b1[0]*S,base1)}"/><path fill="#FF7F66" d="{draw(o2,s2,X-b2[0]*s2,base2)}"/></svg>'
open(R+'/block.svg','w').write(svg)
