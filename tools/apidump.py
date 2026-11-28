import subprocess, sys, zipfile, os, re
cp = [l[3:].strip() for l in open('cp.txt') if l.startswith('CP:')]
jars = [j for j in cp if j.endswith('.jar')]
wanted = [w.strip() for w in open('tools/wanted.txt') if w.strip() and not w.startswith('#')]
index = {}
allnames = open('api-classes.txt', 'w')
for j in jars:
    try:
        z = zipfile.ZipFile(j)
    except Exception:
        continue
    for n in z.namelist():
        if n.endswith('.class') and '$' not in n or n.endswith('.class'):
            fq = n[:-6].replace('/', '.')
            if fq.startswith('net.minecraft') or fq.startswith('net.fabricmc'):
                allnames.write(fq + '\n')
                simple = fq.split('.')[-1]
                index.setdefault(simple, []).append(fq)
allnames.close()
out = open('api-dump.txt', 'w')
cps = os.pathsep.join(jars)
for w in wanted:
    matches = [m for m in index.get(w, [])]
    if not matches:
        out.write(f'### {w}: NOT FOUND\n')
        continue
    for m in matches[:4]:
        r = subprocess.run(['javap', '-public', '-cp', cps, m], capture_output=True, text=True)
        out.write(f'### {m}\n{r.stdout}\n')
out.close()
