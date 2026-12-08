"""Minimal text-level DXF editor: sanitize denormals and replace text values by (layer, old text) or handle."""
import re, sys, json
def read(f):
    raw=open(f,'rb').read().decode('utf-8',errors='surrogateescape')
    nl = '\r\n' if '\r\n' in raw[:2000] else '\n'
    L=raw.split(nl)
    return L, nl
def write(f,L,nl):
    open(f,'wb').write(nl.join(L).encode('utf-8',errors='surrogateescape'))
DEN=re.compile(r'^\s*-?\d+(\.\d+)?[eE]-(\d{3})\s*$')
def sanitize(L):
    n=0
    for i in range(1,len(L),2):
        m=DEN.match(L[i])
        if m and int(m.group(2))>=300: L[i]='0.0'; n+=1
    return n
def strip_embedded(L):
    """Remove the '101 Embedded Object' tail of MTEXT entities (duplicate column data that dxf2dwg misreads)."""
    out=[]; i=0; n=0; cur=None; skipping=False
    while i < len(L)-1:
        c=L[i].strip(); v=L[i+1]
        if c=='0':
            cur=v.strip(); skipping=False
        if cur=='MTEXT' and c=='101' and v.strip()=='Embedded Object':
            skipping=True; n+=1
        if not skipping:
            out.append(L[i]); out.append(v)
        i+=2
    out.extend(L[i:])
    return out, n
