import importlib.util,sys,json
from pathlib import Path
root=Path(__file__).resolve().parent.parent.parent
sp=importlib.util.spec_from_file_location('master',root/'herramientas/master.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);m.OBJ['TP']=-1.7
for k in ['azure','trading']:
 p=root/'videos'/f'2026-11-07-meta-{k}-v2'/'renders'/f'2026-11-07-meta-{k}-v2-corregido.mp4'
 sys.argv=['master.py',str(p)];m.main()
 final=p.with_name(p.stem+'-final.mp4')
 metadata=p.parent/'produccion.json';d=json.loads(metadata.read_text(encoding='utf-8'));d['archivo']=str(final);d['revision']='Entrada de logos corregida';metadata.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
