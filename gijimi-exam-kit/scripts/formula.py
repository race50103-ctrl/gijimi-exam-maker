"""Fix the style of operators within editable Word math and inspect exported PDF."""
import argparse,copy,io,re,zipfile
from pathlib import Path
from lxml import etree as ET
from docx.oxml.ns import qn
from collections import Counter

OPS='＋+－−-=＝×÷±≤≥≠'
MAP=str.maketrans('＋＝－-','+=−−')
def normalize(b,totals):
    rt=ET.fromstring(b,parser=ET.XMLParser(resolve_entities=False,no_network=True))
    orig=''.join((t.text or '') for t in rt.iter(qn('m:t')))
    changed=False
    for run in list(rt.iter(qn('m:r'))):
        ts=run.findall(qn('m:t'))
        if not ts or not any(ch in OPS for t in ts for ch in t.text or ''):continue
        if len(ts)!=1 or any(child.tag not in (qn('m:t'),qn('m:rPr'),qn('w:rPr')) for child in run):
            raise ValueError('Mixed math run requires manual review')
        parts=re.split('(['+re.escape(OPS)+']+)',ts[0].text)
        for i,v in enumerate(parts):
            if not v: continue
            part=copy.deepcopy(run)
            part.find(qn('m:t')).text=v.translate(MAP)
            if i%2:
                totals.update(v.translate(MAP))
                pr=part.find(qn('m:rPr'))
                if pr is None:
                    pr=ET.Element(qn('m:rPr'))
                    part.insert(0,pr)
                for child in list(pr):
                    if child.tag in (qn('m:sty'),qn('m:nor')): pr.remove(child)
                style=ET.SubElement(pr,qn('m:sty'))
                style.set(qn('m:val'),'p')
                for fmt in part.findall(qn('w:rPr')):
                    for it in list(fmt):
                        if it.tag in (qn('w:i'),qn('w:iCs')):fmt.remove(it)
            run.addprevious(part)
        run.getparent().remove(run)
        changed=True
    assert orig.translate(MAP)==''.join((t.text or '') for t in rt.iter(qn('m:t')))
    if not changed:return b
    return ET.tostring(rt,xml_declaration=True,encoding='UTF-8',standalone=True)
def fix(src,dest):
    tally=Counter()
    buf=io.BytesIO()
    with zipfile.ZipFile(src) as zin,zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as zout:
        for n in zin.namelist():
            b=zin.read(n)
            if n.startswith('word/') and n.endswith('.xml') and b'oMath' in b:
                b=normalize(b,tally)
            zout.writestr(n,b)
    with Path(dest).open('xb') as f:f.write(buf.getvalue())
    print('OMML',dict(tally))
def audit(src):
    import pdfplumber
    seen=Counter()
    alerts=[]
    with pdfplumber.open(src) as pdf:
        for i,page in enumerate(pdf.pages,1):
            for ch in page.chars:
                sym=ch['text']
                if sym not in OPS or not sym:continue
                seen.update(sym)
                a,b,c,d,_,_=ch['matrix']
                if abs(a*c+b*d)>0.01*((a*a+b*b)*(c*c+d*d))**0.5 or (sym!='−' and re.search('italic|oblique|slanted',ch['fontname'],re.I)):
                    alerts.append((i,sym,round(ch['x0']),round(ch['top'])))
    print('PDF',dict(seen),'review',alerts)
    if alerts:raise SystemExit(1)
    if not seen:print('No readable operators. Visually inspect images and vector paths.')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('src',type=Path)
    ap.add_argument('dest',type=Path,nargs='?')
    args=ap.parse_args()
    if args.src.suffix.lower()=='.pdf' and not args.dest:audit(args.src)
    elif args.src.suffix.lower()=='.docx' and args.dest and args.dest.suffix.lower()=='.docx':fix(args.src,args.dest)
    else:ap.error('source.docx new.docx OR output.pdf')
