"""Set capacity to 252 in a LibreDWG-produced DXF (text-level, minimal edits)."""
import re, sys, dxfedit

NEW = {'MATERNAL A':'30','MATERNAL B1':'36','MATERNAL B2':'36','MATERNAL C1':'36','MATERNAL C2':'36',
       'LACTANTES A':'24','LACTANTES B':'24','LACTANTES C':'30','TOTAL':'252'}
def plain(t):
    t=re.sub(r'\\[fFHCcQTWA][^;]*;','',t); t=t.replace('{','').replace('}','')
    return re.sub(r'\s+',' ',t).strip().upper()
def setnum(t,new):
    return re.sub(r'\d+(?=\s*NI)', new, t, count=1)

def entities(L):
    """yield (start,end) index ranges (in lines) of each 0-group."""
    starts=[i for i in range(0,len(L)-1,2) if L[i].strip()=='0']
    for a,b in zip(starts, starts[1:]+[len(L)-(len(L)%2)]): yield a,b
def tags(L,a,b): return [(i,L[i].strip(),L[i+1]) for i in range(a,b,2)]

def edit_tables(L, log):
    blocks_to_fix=set()
    ents=list(entities(L))
    for a,b in ents:
        if L[a+1].strip()!='ACAD_TABLE': continue
        T=tags(L,a,b)
        vals=[(i,v) for i,c,v in T if c=='1']
        if not vals or 'PROPUESTA' not in plain(vals[0][1]): continue
        blk=[v.strip() for i,c,v in T if c=='2'][0]; blocks_to_fix.add(blk)
        # cell values: codes 1 and 302 in sequence
        cells=[(i,c,v) for i,c,v in T if c in('1','302')]
        cur=None; changes=[]
        for i,c,v in cells:
            p=plain(v)
            if p in NEW: cur=p; continue
            if cur and re.match(r'^\d+ ?NI.OS',p):
                old=re.search(r'\d+(?=\s*NI)',v).group(0)
                L[i+1]=setnum(v,NEW[cur])
                if c=='302': changes.append((cur,old,NEW[cur])); cur=None
        for ch in changes: log.append(('tabla',blk)+ch)
        # proxy graphic (310 hex, UTF-16LE): same-length replacement
        hx=[(i,v) for i,c,v in T if c=='310']
        if hx:
            joined=''.join(v.strip() for i,v in hx)
            def u16(s): return s.encode('utf-16-le').hex().upper()
            pos=0; ok=0
            for name,old,new in changes:
                if len(old)!=len(new): continue
                for sep in ('  ',' '):
                    pat=u16(old+sep+'NI'); k=joined.upper().find(pat,pos)
                    if k>=0 and k%2==0:
                        joined=joined[:k]+u16(new)+joined[k+len(u16(old)):]; pos=k+len(pat); ok+=1; break
            p=0
            for i,v in hx:
                n=len(v.strip()); L[i+1]=joined[p:p+n]; p+=n
            log.append(('proxy',blk,ok,len(changes)))
    # anonymous table blocks
    inblk=None; rows={}
    for a,b in ents:
        t=L[a+1].strip()
        if t=='BLOCK':
            nm=[v.strip() for i,c,v in tags(L,a,b) if c=='2']
            inblk=nm[0] if nm and nm[0] in blocks_to_fix else None; rows={}
        elif t=='ENDBLK':
            if inblk:
                n=0
                for y,d in rows.items():
                    if 'name' in d and 'val' in d and d['name'] in NEW:
                        i=d['val']; L[i+1]=setnum(L[i+1],NEW[d['name']]); n+=1
                log.append(('bloque',inblk,n))
            inblk=None
        elif inblk and t=='MTEXT':
            T=tags(L,a,b)
            y=round(float([v for i,c,v in T if c=='20'][0]),2)
            for i,c,v in T:
                if c=='1':
                    p=plain(v)
                    if p in NEW: rows.setdefault(y,{})['name']=p
                    elif re.match(r'^\d+ ?NI.OS',p): rows.setdefault(y,{})['val']=i
    return L

# room labels in XREF A-00: x, y, old, new
A00=[(27.50,4.02,'19','24','LACTANTES A'),(53.80,7.16,'27','30','LACTANTES C'),(20.66,17.76,'30','36','MATERNAL B1'),
     (36.48,17.76,'30','36','MATERNAL B2'),(47.15,17.79,'30','36','MATERNAL C1'),(42.40,11.04,'26','36','MATERNAL C2'),
     (36.38,3.31,'43','48','SUM LA-LB'),(48.90,9.91,'27','30','SUM LC'),(29.86,10.25,'84','102','SUM MATERNALES')]
def edit_labels(L, log):
    for a,b in entities(L):
        if L[a+1].strip() not in ('TEXT','MTEXT'): continue
        T=tags(L,a,b)
        if not any(c=='8' and v.strip()=='TXT - Capacidad' for i,c,v in T): continue
        x=float([v for i,c,v in T if c=='10'][0]); y=float([v for i,c,v in T if c=='20'][0])
        for X,Y,old,new,name in A00:
            if abs(x-X)<0.6 and abs(y-Y)<0.6:
                for i,c,v in T:
                    if c=='1' and re.search(r'\b'+old+r'\b',v):
                        L[i+1]=v.replace(old,new,1); log.append(('rotulo',name,old,new))
    return L

if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2]
    L,nl=dxfedit.read(src); log=[]
    if len(sys.argv)>3 and sys.argv[3]=='dwg':
        log.append(('saneados',dxfedit.sanitize(L)))
        L,n=dxfedit.strip_embedded(L); log.append(('embedded',n))
    L=edit_tables(L,log); L=edit_labels(L,log)
    dxfedit.write(dst,L,nl)
    for l in log: print(' ',l)
