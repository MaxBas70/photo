from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import json, sys, re

ROOT = Path(__file__).resolve().parent
SIZES = {"fb":(1200,1200),"ig":(1080,1350),"li":(1200,1200),"pin":(1000,1500)}
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def render(job):
    brand, channel = job["brand"], job["channel"]
    assert brand in ("tophost","misterdomain")
    assert re.fullmatch(r"[a-z0-9-]+",job["slug"])
    w,h = SIZES[channel]
    bg,fg = ("#FFD500","#17283B") if brand=="tophost" else ("#142C46","#FFFFFF")
    im=Image.new("RGB",(w,h),bg)
    d=ImageDraw.Draw(im)
    logo=Image.open(ROOT/"assets"/("logo-"+brand+".webp")).convert("RGBA")
    logo.thumbnail((w-120,130))
    d.rectangle((0,0,w,190),fill="white")
    im.paste(logo,((w-logo.width)//2,(190-logo.height)//2),logo)
    d.text((60,225),job["series"],font=ImageFont.truetype(FONT,36),fill=fg)
    y=300
    for size in range(90,29,-2):
        f=ImageFont.truetype(FONT,size)
        lines=[]
        for word in job["title"].split():
            if lines and d.textlength(lines[-1]+" "+word,font=f)<=w-120:
                lines[-1]+=" "+word
            else: lines.append(word)
        if all(d.textlength(s,font=f)<=w-120 for s in lines) and len(lines)*(size+15)<=350: break
    else: raise ValueError("Title too long")
    for line in lines:
        d.text((60,y),line,font=f,fill=fg); y+=size+15
    if brand=="tophost":
        asset=ROOT/"assets"/job["mascot"] if "mascot" in job else ROOT.parent/"PAPPAGALLO-Recuperato.jpg"
        if asset.resolve()!=(ROOT.parent/"PAPPAGALLO-Recuperato.jpg").resolve() and asset.parent.resolve()!=(ROOT/"assets").resolve(): raise ValueError("Invalid asset")
        mascot=Image.open(asset).convert("RGBA")
        mascot.thumbnail((w-120,h-y-100))
        im.paste(mascot,((w-mascot.width)//2,y+25),mascot)
    else:
        for i in range(3):
            yy=y+40+i*95
            d.rounded_rectangle((100,yy,w-100,yy+70),radius=15,outline="#FF9B42",width=5)
            d.ellipse((w-160,yy+25,w-140,yy+45),fill="#FF9B42")
    out=ROOT/brand/(job["slug"]+"-"+channel+".jpg")
    if out.exists(): raise FileExistsError(out)
    out.parent.mkdir(exist_ok=True)
    im.save(out,quality=94)
    with Image.open(out) as check:
        assert check.size==(w,h) and check.format=="JPEG"
        check.verify()
    print(out)

if __name__=="__main__":
    for job in json.loads(Path(sys.argv[1]).read_text()): render(job)
