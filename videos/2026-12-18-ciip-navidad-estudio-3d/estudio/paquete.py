from pathlib import Path
import zipfile
root=Path(__file__).resolve().parents[1]
dest=root/'renders'/(root.name+'-fuentes.zip')
paths=[root/x for x in ['index.html','brief.json','meta.json','package.json','hyperframes.json','hyperframes.lock.json','PROMPT.md','README.md','REVIEW.md','COMPARATIVA.md','revision/segunda.jpg','revision/tiempos.jpg','revision/control.json']]
for folder in ['compositions','guion','assets']:
    paths.extend(p for p in (root/folder).rglob('*') if p.is_file() and not any(i.startswith('.') for i in p.relative_to(root).parts))
paths.extend(p for p in (root/'estudio').iterdir() if p.is_file() and p.suffix in ['.py','.mjs','.js','.html','.ttf','.json'])
with zipfile.ZipFile(dest,'x') as z:
    for p in paths:
        name=p.relative_to(root)
        assert p.is_file() and not p.is_symlink()
        z.write(p,root.name+'/'+name.as_posix(),compress_type=zipfile.ZIP_STORED if p.suffix in ['.mp4','.jpg','.mp3'] else zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
    assert not z.testzip()
    print('Paquete íntegro',len(z.infolist()),'archivos',dest.stat().st_size,'bytes')
