"""Dependency-free smoke tests (Python 3 + Node.js) for actual inline JS.
Tests the extractor and matrix label projection, not live PDF/CDN or browser storage.
"""
import json, re, shutil, subprocess, tempfile
from pathlib import Path
s=(Path(__file__).resolve().parents[1]/'index.html').read_text(encoding='utf-8')
config=json.loads(re.search(r'<script id="cleanProjectSeed"[^>]*>(.*?)</script>',s,re.S)[1])
assert config['theories']==[] and all(not t['keywords'] for t in config['themes'])
assert 'methodPatterns' not in s and 'theoryPatterns' not in s
if not shutil.which('node'):
    print('Node.js unavailable: empty configuration checked; JS tests skipped.'); raise SystemExit(0)
extractor=s[s.index('function atlasDiscover('):s.index('function classify(')]
projection=s[s.index('function atlasLabels('):s.index('function renderTheory(')]
js=extractor+'\n'+projection+'''\nconst assert=require('node:assert/strict');
let records=[];
assert.deepEqual(atlasLabels('methods'),[]);
assert.deepEqual(atlasLabels('theories'),[]);
assert.deepEqual(atlasDiscover('',[]).methods,[]);
assert.deepEqual(atlasDiscover('', ['No specific method is stated.']).methods,[]);
const engineering=atlasDiscover('',Array(9).fill('Introduction only.').concat(['We used finite element analysis. We employed electron microscopy.']));
assert.deepEqual(engineering.methods,['finite element analysis','electron microscopy']);
assert.equal(engineering.classificationEvidence.methods[0].page,10);
const social=atlasDiscover('', ['本研究采用问卷调查法，运用层次分析法，基于资源依赖理论。']);
assert.deepEqual(social.methods,['问卷调查法','层次分析法']);
assert.deepEqual(social.theories,['资源依赖理论']);
const biology=atlasDiscover('', ['We performed high-performance liquid chromatography and used RNA sequencing.']);
assert.deepEqual(biology.methods,['high-performance liquid chromatography','RNA sequencing']);
const medicine=atlasDiscover('', ['We used a randomized controlled trial.']);
assert.deepEqual(medicine.methods,['randomized controlled trial']);
const noRefs=atlasDiscover('', ['No specific method.\\nReferences\\nWe used electron microscopy.']);
assert.deepEqual(noRefs.methods,[]);
records=[engineering,social,biology,medicine];
assert.equal(atlasLabels('methods').length,7);
assert.deepEqual(atlasLabels('theories'),['资源依赖理论']);
records=[];
assert.deepEqual(atlasLabels('methods'),[]);
assert.deepEqual(atlasLabels('theories'),[]);
console.log('Dynamic classification: PASS (empty, multilingual, cross-domain, page 10, references, project projection).');
'''
with tempfile.TemporaryDirectory() as d:
    f=Path(d)/'test.cjs'; f.write_text(js,encoding='utf-8'); subprocess.run(['node',str(f)],check=True)
