import re, hashlib, io
from pathlib import Path

def extract(name, data):
    ext=Path(name).suffix.lower()
    if ext=='.txt': return data.decode('utf-8-sig')
    if ext=='.pdf':
        from pypdf import PdfReader
        return '\n'.join(p.extract_text() or '' for p in PdfReader(io.BytesIO(data)).pages)
    if ext=='.docx':
        from docx import Document
        d=Document(io.BytesIO(data))
        return '\n'.join([p.text for p in d.paragraphs]+[' | '.join(c.text for c in r.cells) for t in d.tables for r in t.rows])
    raise ValueError('Unsupported format')

RULES={'Contract': ['agreement','contract','party','termination'], 'Financial':['invoice','payment','amount','receipt'], 'Correspondence':['subject:','dear','regards','from:'], 'Policy':['policy','procedure','compliance','guidelines']}
def classify(text):
    scores={k:sum(bool(re.search(r'\b'+re.escape(w)+r'(?!\w)',text,re.I)) for w in words) for k,words in RULES.items()}
    best=max(scores.values()); winners=[k for k,v in scores.items() if v==best]
    return winners[0] if best and len(winners)==1 else 'Unclassified'

def inspect(name,data):
    t=extract(name,data)
    return {'name':name,'hash':hashlib.sha256(data).hexdigest(),'text':t,'category':classify(t),'status':'Pending','notes':'','emails':len(set(re.findall(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',t))), 'phones':len(set(re.findall(r'(?<!\w)(?:\+?\d[\d ()-]{8,16}\d)(?!\w)',t))),'extraction':'OK' if t.strip() else 'No extractable text'}

def matches(text, query):
    return query.casefold() in text.casefold()

def safe_cell(v):
    return "'"+v if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@')) else v
