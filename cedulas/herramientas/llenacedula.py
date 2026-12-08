import uno, sys, time, subprocess, datetime
from com.sun.star.beans import PropertyValue
src, dst = sys.argv[1], sys.argv[2]
p = subprocess.Popen(['soffice','--headless','--invisible','--norestore',
    '--accept=socket,host=localhost,port=2002;urp;'])
ctx=None
for i in range(60):
    try:
        lc = uno.getComponentContext()
        res = lc.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", lc)
        ctx = res.resolve("uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext"); break
    except Exception: time.sleep(1)
smgr = ctx.ServiceManager
desk = smgr.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
def pv(n,v):
    x=PropertyValue(); x.Name=n; x.Value=v; return x
doc = desk.loadComponentFromURL(uno.systemPathToFileUrl(src), "_blank", 0, (pv("Hidden",True),))
sh = doc.Sheets.getByName("8 SALAS ADECUACIÓN")
YEL = 0xFFF2A8
V = {}   # cell -> value
F = set()  # flagged (to verify)
def s(c, v, flag=False):
    V[c]=v
    if flag: F.add(c)
# Encabezado
s('E11','TIJUANA'); s('J11','TIJUANA'); s('E12','U-1448'); s('J12','GUARDERIA SUEÑOS Y SONRISAS, S.C.')
# Capacidad propuesta
for c,v in zip(['E17','E18','E19','E20','E21','E22','E23','E24'],[24,24,30,30,36,36,36,36]): s(c,v)
# Superficies por nivel
s('N16','N/A'); s('N17','SI'); s('P17',1197.46); s('N18','N/A'); s('P18',''); s('N19','N/A')
s('N25','EXPROFESO',True); s('O26',1664.48)
s('H29','SI'); s('H31','N/A'); s('H33','N/A')
s('K31','SI'); s('M31','1 ESPACIO'); s('Q30',256.90)
# Requisitos obligatorios
for c,v,f in [('P38','SI',0),('P39','N/A',0),('P40','N/A',0),('P41','SI',1),('P42','SI',1),('P43','SI',1),
              ('P44','SI',0),('P45','SI',0),('P46','SI',0),('P47','SI',0)]: s(c,v,bool(f))
# Salas de atencion
areas=[40.85,41.55,44.18,41.53,48.78,48.93,50.78,49.70]
for i,a in enumerate(areas):
    r=61+i; s(f'F{r}','SI'); s(f'G{r}','PLANTA BAJA'); s(f'I{r}',a); s(f'L{r}','NATURAL'); s(f'M{r}','NATURAL'); s(f'N{r}',1.03)
# SUM
for r in (76,77,78,79,82):
    s(f'F{r}','N/A'); s(f'G{r}',''); s(f'I{r}',''); s(f'L{r}',''); s(f'M{r}',''); s(f'N{r}','')
for r,a in ((80,52.25),(81,35.36),(83,112.53)):
    s(f'F{r}','SI'); s(f'G{r}','PLANTA BAJA'); s(f'I{r}',a); s(f'L{r}','NATURAL'); s(f'M{r}','NATURAL'); s(f'N{r}',1.03)
# Locales indispensables
loc = {88:('SI','PLANTA BAJA',23.6,'NATURAL','NATURAL',1.82), 90:('SI','PLANTA BAJA',12.00,'NATURAL','NATURAL',0.9),
       91:('SI','PLANTA BAJA',40.86,'NATURAL','NATURAL',1.0), 93:('SI','PLANTA BAJA',9.24,'MECÁNICA','ARTIFICIAL',0.9),
       95:('SI','PLANTA BAJA',19.53,'MECÁNICA','ARTIFICIAL',0.9), 96:('SI','PLANTA BAJA',24.88,'NATURAL','NATURAL',0.9)}
for r,(e,u,a,vv,ii,d) in loc.items():
    s(f'F{r}',e); s(f'G{r}',u); s(f'H{r}',a, r==88); s(f'L{r}',vv, r in (93,95)); s(f'M{r}',ii, r in (93,95)); s(f'N{r}',d,True)
s('N89',0.9); s('F92','SI'); s('F94','SI',True); s('F97','SI',True)
s('F98','SI'); s('G98','PLANTA BAJA'); s('H98',16); s('L98','NATURAL',True); s('M98','NATURAL',True); s('N98',1.2,True)
s('F99','SI'); s('H99',20); s('F100','SI'); s('H100',0.85,True); s('F101','SI'); s('H101',1.2,True); s('F102','NO'); s('F103','SI')
# Locales necesarios
nec = {113:('SI','PLANTA BAJA',5.36), 116:('SI','PLANTA BAJA',27.48), 117:('SI','PLANTA BAJA',3.70), 118:('N/A','',''),
       119:('SI','PLANTA BAJA',10.03), 120:('SI','PLANTA BAJA',2.36), 123:('SI','PLANTA BAJA',19.67),
       124:('SI','PLANTA BAJA',15.99), 125:('SI','PLANTA BAJA',5.74), 126:('SI','PLANTA BAJA',5.74),
       127:('SI','PLANTA BAJA',''), 128:('SI','PLANTA BAJA',7.04), 129:('SI','PLANTA BAJA',''), 130:('SI','PLANTA BAJA',3.19)}
for r,(e,u,a) in nec.items():
    s(f'F{r}',e); s(f'G{r}',u); s(f'H{r}',a, r in (125,126,127,129))

vent = {113:('MECÁNICA','ARTIFICIAL'),119:('NATURAL','NATURAL'),120:('MECÁNICA','ARTIFICIAL'),123:('MECÁNICA','ARTIFICIAL'),
        124:('NATURAL','NATURAL'),130:('MECÁNICA','ARTIFICIAL')}
for r,(a,b) in vent.items(): s(f'L{r}',a,True); s(f'M{r}',b,True)
for r in (116,117,119,120,123,124,125,126,127,130): s(f'N{r}',0.9,True)
s('N113',1.2); s('F114','EXTERIOR'); s('F115',2.0,True)
s('F121','SI'); s('F122','SI')
s('F134','SI'); s('G134','PLANTA BAJA'); s('H134',6.69); s('L134','NATURAL'); s('M134','NATURAL'); s('N134',0.9,True)
s('F135','NO')
import json,os
for c,v in json.loads(os.environ.get('OVR','{}')).items(): V[c]=v
for c,v in V.items():
    cell = sh.getCellRangeByName(c)
    if isinstance(v,(int,float)) and v!='': cell.setValue(v)
    else: cell.setString(str(v))
    if c in F: cell.CellBackColor = YEL
sh.getCellRangeByName('O11').setFormula('=DATE(2026;12;8)')
doc.calculateAll()
def g(c): 
    x=sh.getCellRangeByName(c); return x.getString()
print("CAP OFERTADA", g('E25'))
for r in list(range(61,69))+[80,81,83]: print(g(f'B{r}').strip(), '| prop', g(f'H{r}'), '| area', g(f'I{r}'), '| real', g(f'K{r}'), '| pts', g(f'P{r}'))
print("JUEGOS req", g('N85'), "pts", g('P85'))
for r in (88,90,91,93,95,96,98,99,100,101): print(g(f'B{r}').strip() or g(f'D{r}'), '| area', g(f'H{r}'), '| req', g(f'I{r}'))
print("RESULT row108:", [g(c) for c in ('B108','F108','I108','L108','O108')])
print("CAPACIDAD RESULTANTE", g('F138'), "PUNTAJE", g('P138'))
for c in ('P61','P76','P85','P88','P113','P134'): print(c, g(c))
import os
if os.environ.get('DUMPD'):
    d=doc.Sheets.getByName('Datos')
    for r in list(range(84,92))+list(range(115,129))+[135,136]:
        vals=[d.getCellRangeByName(f'{c}{r}').getString() for c in ('O','Q','R','T','V','X','W','Z','AA','AC','AE','AF','AG','AH')]
        print('D',r,vals)
    for c in ('AF84','AH115','AH135','AL60','AL61','AL56'): print(c, d.getCellRangeByName(c).getString())
doc.storeToURL(uno.systemPathToFileUrl(dst), (pv("FilterName","Calc MS Excel 2007 XML"),))
doc.close(True)
try: desk.terminate()
except Exception: pass
p.wait(timeout=30)
