"""Build the editable deck, standalone HTML, notes, PDF and contact sheet."""
import base64
import html
import json
import os
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps
import pymupdf
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Emu, Pt

from slides import deck

ROOT=Path(__file__).resolve().parent
ASSETS=ROOT/"assets"


def photo(item):
    with Image.open(ASSETS/item["file"]) as original:
        im=ImageOps.exif_transpose(original).convert("RGB")
    if item["crop"]:
        l,t,r,b=item["crop"]
        im=im.crop((round(l*im.width),round(t*im.height),round(r*im.width),round(b*im.height)))
        im=ImageOps.fit(im,(round(item["w"]*1.5),round(item["h"]*1.5)),Image.Resampling.LANCZOS)
    factor=min(item["w"]/im.width,item["h"]/im.height)
    w,h=im.width*factor,im.height*factor
    pos=(item["x"]+(item["w"]-w)/2,item["y"]+(item["h"]-h)/2,w,h)
    buf=BytesIO()
    mime="png" if item["file"].endswith("png") else "jpeg"
    im.save(buf,format=mime,quality=90)
    return pos,mime,buf.getvalue()


def divstyle(pos):
    x,y,w,h=pos
    return f"left:{x:.2f}px;top:{y:.2f}px;width:{w:.2f}px;height:{h:.2f}px;"


def escaped(v):
    return html.escape(str(v),quote=True)


def anchor(content,link):
    if not link:
        return content
    return f'<a href="{escaped(link)}" target="_blank" rel="noopener noreferrer">{content}</a>'


def px(n):
    return Emu(round(n*9525))


def rgb(hex_value):
    return RGBColor.from_string(hex_value[1:])


def build(slides):
    prs=Presentation()
    prs.slide_width,prs.slide_height=px(1280),px(720)
    prs.core_properties.title="온디바이스 졸음 방지 시스템"
    prs.core_properties.author="임베디드시스템 2조"
    sections=[]
    for idx,s in enumerate(slides,1):
        page=prs.slides.add_slide(prs.slide_layouts[6])
        page.background.fill.solid();page.background.fill.fore_color.rgb=rgb(s.bg)
        parts=[]
        for a in s.items:
            pos=tuple(a[k] for k in ("x","y","w","h"))
            rect=tuple(px(n) for n in pos)
            style=divstyle(pos)
            if a["kind"]=="box":
                shape=page.shapes.add_shape(MSO_SHAPE.RECTANGLE,*rect)
                shape.fill.solid();shape.fill.fore_color.rgb=rgb(a["color"]);shape.line.fill.background()
                shape.shadow.inherit=False
                parts.append(f'<div aria-hidden="true" class="item" style="{style}background:{a["color"]}"></div>')
            elif a["kind"]=="arrow":
                x,y,dx,dy=pos
                connector=page.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,px(x),px(y),px(x+dx),px(y+dy))
                connector.line.width=Pt(1.8)
                connector.line.color.rgb=rgb(a["color"])
                tip=OxmlElement("a:tailEnd");tip.set("type","triangle")
                connector.line._get_or_add_ln().append(tip)
                # The schematic uses rightward signal paths and an upward power feed.
                points=f"{dx-10},-5 {dx},0 {dx-10},5" if dx else f"-5,{dy+10} 0,{dy} 5,{dy+10}"
                parts.append(f'<svg class="item" aria-hidden="true" style="left:{x}px;top:{y}px;width:1px;height:1px;overflow:visible"><line x1="0" y1="0" x2="{dx}" y2="{dy}" stroke="{a["color"]}" stroke-width="2.4"/><polygon points="{points}" fill="{a["color"]}"/></svg>')
            elif a["kind"]=="photo":
                bounds,mime,data=photo(a)
                pic=page.shapes.add_picture(BytesIO(data),*(px(n) for n in bounds))
                pic._element.nvPicPr.cNvPr.set("descr",a["alt"])
                if a["link"]:pic.click_action.hyperlink.address=a["link"]
                src=f'data:image/{mime};base64,'+base64.b64encode(data).decode()
                tag=f'<img class="item" style="{divstyle(bounds)}" src="{src}" alt="{escaped(a["alt"])}">'
                parts.append(anchor(tag,a["link"]))
            else:
                box=page.shapes.add_textbox(*rect);tf=box.text_frame
                tf.auto_size=MSO_AUTO_SIZE.NONE;tf.word_wrap=False;tf.vertical_anchor=MSO_ANCHOR.MIDDLE
                tf.margin_left=tf.margin_top=tf.margin_right=tf.margin_bottom=0
                run=tf.paragraphs[0].add_run();run.text=a["value"]
                if a["link"]:run.hyperlink.address=a["link"]
                font=run.font;font.name="Noto Sans KR";font.size=Pt(a["size"]*.75)
                font.bold=a["bold"];font.color.rgb=rgb(a["color"])
                pr=run._r.get_or_add_rPr();pr.set("lang","ko-KR")
                ea=OxmlElement("a:ea");ea.set("typeface","Noto Sans KR");pr.append(ea)
                style+=f'font-size:{a["size"]}px;color:{a["color"]};font-weight:{740 if a["bold"] else 500}'
                parts.append(f'<div class="item txt" style="{style}"><span>'+anchor(escaped(a["value"]),a["link"])+'</span></div>')
        page.notes_slide.notes_text_frame.text=s.note
        sections.append(f'<section aria-label="{escaped(s.title)}" style="background:{s.bg}">'+''.join(parts)+'</section>')
    prs.save(ROOT/"presentation.pptx")
    template=(ROOT/"layout.html").read_text(encoding="utf8")
    font=base64.b64encode((ASSETS/"WantedSansVariable.woff2").read_bytes()).decode()
    final=template.replace("@@FONT@@",font).replace("@@SLIDES@@","\n".join(sections)).replace("@@NOTES@@",json.dumps([s.note for s in slides],ensure_ascii=False))
    (ROOT/"index.html").write_text(final,encoding="utf8")
    (ROOT/"script.md").write_text("# 임베디드시스템 2조 최종발표 대본\n"+"".join(f"\n## {i}. {s.title}\n\n{s.note}\n" for i,s in enumerate(slides,1) if s.note),encoding="utf8")


def export(slides):
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel=os.environ.get("CHROME_CHANNEL","chrome"))
        page=browser.new_page(viewport={"width":1280,"height":720},offline=True)
        page.goto((ROOT/"index.html").as_uri())
        page.evaluate("document.fonts.ready")
        assert page.evaluate("document.fonts.check('700 32px Wanted','졸음')")
        for i,s in enumerate(slides):
            if i:page.keyboard.press("ArrowRight")
            assert page.locator("section.active").get_attribute("aria-label")==s.title
            overflow=page.locator("section.active .txt").evaluate_all("""els=>els.filter(e=>{
                let a=e.getBoundingClientRect(),b=e.firstElementChild.getBoundingClientRect();
                return b.right>a.right+1||b.bottom>a.bottom+1||b.right>1280||b.bottom>720
            }).map(e=>e.innerText)""")
            assert not overflow,(i+1,overflow)
        page.keyboard.press("n");assert page.locator("aside").inner_text()==slides[-1].note
        page.emulate_media(media="print")
        page.pdf(path=ROOT/"presentation.pdf",prefer_css_page_size=True,print_background=True)
        browser.close()
    with pymupdf.open(ROOT/"presentation.pdf") as doc:
        assert len(doc)==len(slides)
        sheet=Image.new("RGB",(4*336,((len(doc)+3)//4)*194),"#CFD9E7")
        for i,(p,s) in enumerate(zip(doc,slides,strict=True)):
            text="".join(p.get_text().split())
            for item in s.items:
                if item["kind"]=="text":
                    assert "".join(item["value"].split()) in text,(i+1,item["value"])
            pic=p.get_pixmap(matrix=pymupdf.Matrix(.345,.345))
            im=Image.frombytes("RGB",(pic.width,pic.height),pic.samples)
            sheet.paste(im,(i%4*336+2,i//4*194+2))
        sheet.save(ROOT/"preview.jpg",quality=92)


if __name__=="__main__":
    slides=deck()
    build(slides)
    export(slides)
