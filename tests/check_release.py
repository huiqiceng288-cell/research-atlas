"""Static check of the original PUBLIC index.html, not a proof of privacy/security."""
import json, re, subprocess, shutil, tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text(encoding='utf-8')
for k,v in {'seed':[], 'figSeed':{}, 'markSeed':[], 'v6Hashes':{}, 'gapSeed':{}, 'cleanGapSeed':[], 'cleanFrameworkSeed':''}.items():
    m=re.search(r'<script id="'+k+r'"[^>]*>(.*?)</script>',s,re.S)
    assert m and json.loads(m[1])==v, k
assert not re.search(r'sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}',s), 'possible credential'
assert 'class ZoteroClient' in s and 'function v8Switch(' in s and 'function v8Export(' in s
assert 'READING_RULES' in s
config=json.loads(re.search(r'<script id="cleanProjectSeed"[^>]*>(.*?)</script>',s,re.S)[1])
assert config['theories']==[] and all(not t['keywords'] for t in config['themes'])
assert 'methodPatterns' not in s and 'theoryPatterns' not in s
if shutil.which('node'):
    with tempfile.TemporaryDirectory() as d:
        for n,m in enumerate(re.finditer(r'<script(?P<attr>[^>]*)>(?P<js>.*?)</script>',s,re.S)):
            if 'application/json' in m['attr']:continue
            f=Path(d)/f'{n}.js';f.write_text(m['js'],encoding='utf-8')
            subprocess.run(['node','--check',str(f)],check=True)
    print('JavaScript syntax: PASS')
else: print('Node.js not installed; JavaScript syntax check skipped.')
print('Empty seeds, credential pattern scan and required entry points: PASS')
