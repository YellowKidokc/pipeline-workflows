"""Read-only, WAL-aware inputs and owned candidate graph targets."""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import sqlite3
import sys
from collections import Counter

import cocoindex as coco

OS_ROOT = pathlib.Path(os.environ.get('DAVID_OS_ROOT', 'D:/GitHub/David-OSv3'))
sys.path.insert(0, str(OS_ROOT))
from engine import registry
from fis import gate

SCHEMA = 'registry-coco/1'
HUB = 'canonical-rebuild'


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def fingerprint(value):
    return hashlib.sha256(encode(value).encode()).hexdigest()


def home():
    return pathlib.Path(os.environ.get('COCO_HOME', pathlib.Path(os.environ.get('LOCALAPPDATA', pathlib.Path.home()))/'David-OS/COCO_REGISTRY')).resolve()


def pilot_root():
    return pathlib.Path(os.environ.get('PILOT_ROOT', pathlib.Path.home()/'Documents/faiththruphysics.com/10_VAULTS/01_Working/Canonical Rebuild')).resolve()


def owned_home():
    root = home()
    forbidden = [pilot_root(), pathlib.Path(os.environ.get('THEOPHYSICS_DB', 'D:/GitHub/Canonizationv1/theophysics_pipeline.db')).resolve().parent,
                 pathlib.Path(__file__).resolve().parent]
    if any(root == p or root.is_relative_to(p) for p in forbidden):
        raise ValueError('Coco output/state must be outside source trees')
    marker = root/'OWNER.json'
    if not marker.exists() and root.exists() and any(root.iterdir()):
        raise ValueError('Refusing an existing non-owned output directory')
    root.mkdir(parents=True, exist_ok=True)
    if marker.exists():
        if json.loads(marker.read_text(encoding='utf-8')).get('owner') != SCHEMA:
            raise ValueError('Owned-state marker does not match')
    else:
        marker.write_text(encode({'owner':SCHEMA,'source_mutations':False}),encoding='utf-8')
    return root


@coco.fn
def snapshot(path: str, tables: list[str]) -> dict:
    """Transaction sees committed WAL content, without checkpointing the source."""
    source = pathlib.Path(path).resolve(strict=True)
    allowed = {'papers','truth_predicates','files','works','versions','series','nabla'}
    if not set(tables) <= allowed:
        raise ValueError('Unsupported snapshot tables')
    with sqlite3.connect(source.as_uri()+'?mode=ro',uri=True) as con:
        con.row_factory = sqlite3.Row
        con.execute('BEGIN')
        values = {}
        for table in tables:
            rows = [dict(r) for r in con.execute('SELECT * FROM '+table)]
            # Observation heartbeats are not semantic changes. Content SHA-256,
            # extraction errors, metadata and review rulings remain tracked.
            for row in rows:
                for field in ('last_seen','first_seen','created_at','scanned_at'):
                    row.pop(field,None)
            values[table] = sorted(rows,key=encode)
    return {'source':str(source), 'tables':values, 'fingerprint':fingerprint(values)}


@coco.fn(memo=True)
def source_text(path: str, sha256: str) -> dict:
    source = pathlib.Path(path)
    root = pilot_root()
    if not source.resolve().is_relative_to(root) or gate.unsafe(source,gate.defaults()):
        raise ValueError('Source escapes accepted pilot or is protected')
    if registry.sha256_file(str(source)) != sha256:
        raise ValueError('Source changed since registry inventory: '+str(source))
    text, readable, error, method = registry.extract(source)
    if readable != 'yes':
        raise ValueError(error or 'Source extraction failed: '+str(source))
    if registry.sha256_file(str(source)) != sha256:
        raise ValueError('Source changed during extraction: '+str(source))
    log = owned_home()/'extractions.jsonl'
    with log.open('a',encoding='utf-8') as out:
        out.write(encode({'path':path,'sha256':sha256,'method':method})+'\n')
    return {'text':text,'sha256':sha256,'extraction_method':method,'partial':False}


@coco.fn(memo=True)
def project_registry(data: dict) -> tuple[list[dict],list[dict]]:
    rows = data['tables']
    files = [r for r in rows['files'] if pathlib.Path(r['root']).resolve()==pilot_root()]
    if not files:
        raise ValueError('Accepted pilot has no registry file records')
    if any(r['present'] and r['readable']=='failed' for r in files):
        raise ValueError('Extraction failure in pilot registry; graph held')
    versions = {r['version_id']:r for r in rows['versions']}
    work_ids = {versions[r['version_id']]['work_id'] for r in files}
    selected_versions = [r for r in rows['versions'] if r['work_id'] in work_ids]
    nodes, edges = [], []
    provenance = {'source_system':'stage1-registry','source':data['source'],'hub':HUB,'schema':SCHEMA}
    def node(identity, kind, record, status):
        nodes.append({'id':identity,'type':kind,'record':record,'record_status':status,'provenance':provenance})
    def edge(a,b,kind):
        edges.append({'from_id':a,'to_id':b,'rel_type':kind,'record_status':'observed-registry-link','provenance':provenance})
    for work in rows['works']:
        if work['work_id'] in work_ids:
            node('registry:'+HUB+':'+work['work_id'], 'Work' if work.get('record_type','work')=='work' else work['record_type'].capitalize(), work,
                 'human-record-type-ruling' if work.get('record_type_ruling_json') else 'proposed')
    nabla = {r['version_id']:r for r in rows['nabla']}
    for version in selected_versions:
        vid='registry:'+HUB+':'+version['version_id']
        node(vid,'Version',{'version':version,'nabla':nabla.get(version['version_id'])},version['status'])
        edge('registry:'+HUB+':'+version['work_id'],vid,'HAS_VERSION')
    for file in files:
        identity='registry:'+HUB+':file:'+fingerprint(file['path'])
        node(identity,'FileInstance',file,'present' if file['present'] else 'missing-path')
        edge('registry:'+HUB+':'+file['version_id'],identity,'CARRIED_BY')
        if file['present'] and file['readable']=='yes':
            text=source_text(file['path'],file['sha256'])
            tid=identity+':text:'+file['sha256']
            node(tid,'SourceText',text,'observed-extracted-text')
            edge(identity,tid,'HAS_TEXT')
    return nodes,edges


@coco.fn
def verify_sources(data: dict) -> None:
    for row in data['tables']['files']:
        if pathlib.Path(row['root']).resolve()!=pilot_root() or not row['present']:
            continue
        path=pathlib.Path(row['path'])
        if not path.resolve().is_relative_to(pilot_root()) or gate.unsafe(path,gate.defaults()):
            raise ValueError('Protected or escaping pilot source')
        if not row.get('sha256') or registry.sha256_file(str(path))!=row['sha256']:
            raise ValueError('Source changed since registry observation: '+str(path))


@coco.fn
def namespace_legacy(nodes: list[dict], edges: list[dict], source: str, axiom_source: str) -> tuple[list[dict],list[dict]]:
    mapping={n['id']:'legacy:'+n['type'].lower()+':'+n['id'] for n in nodes}
    if len(mapping)!=len(nodes):
        raise ValueError('Duplicate legacy graph IDs before namespacing')
    result=[]
    for original in nodes:
        row=dict(original)
        row['source_id']=row['id']
        row['id']=mapping[row['id']]
        if row['type']=='Axiom':
            row['type']='AxiomCandidate'
            row['recorded_status']=row.pop('status',None)
        row['record_status']='heuristic-mention' if row['type']=='Entity' else 'source-recorded-not-admitted'
        row['provenance']={'source_system':'axiom-candidates' if row['type']=='AxiomCandidate' else 'canonization-legacy',
                           'source':axiom_source if row['type']=='AxiomCandidate' else source,'schema':SCHEMA}
        if row['type']=='Entity':
            row['provenance']={'source_system':'heuristic-mentions','sources':[source,axiom_source],'schema':SCHEMA}
        result.append(row)
    provenance={n['id']:n['provenance'] for n in result}
    links=[{**e,'from_id':mapping[e['from_id']],'to_id':mapping[e['to_id']],
            'record_status':'heuristic' if e['rel_type']=='MENTIONS' else 'source-recorded',
            'provenance':provenance[mapping[e['from_id']]]} for e in edges]
    return result,links


@coco.fn
def validate(nodes: list[dict], edges: list[dict]) -> dict:
    ids=[n['id'] for n in nodes]
    if len(set(ids))!=len(ids):
        raise ValueError('Duplicate node IDs; targets held')
    known=set(ids)
    if any(e['from_id'] not in known or e['to_id'] not in known for e in edges):
        raise ValueError('Dangling edge; targets held')
    if any(not n.get('provenance') or not n.get('record_status') for n in nodes):
        raise ValueError('Missing graph lineage/status')
    if any(not e.get('provenance') or not e.get('record_status') for e in edges):
        raise ValueError('Missing edge lineage/status')
    return {'status':'pass','nodes':len(nodes),'edges':len(edges),'duplicate_ids':0,'dangling_edges':0,
            'types':dict(Counter(n['type'] for n in nodes)),'source_mutations':False,'new_ai_calls':0}


@coco.fn
def exact_links(nodes: list[dict]) -> list[dict]:
    papers={}
    for n in nodes:
        if n['type']=='Paper' and n.get('source_sha256'):
            papers.setdefault(n['source_sha256'],[]).append(n['id'])
    links=[]
    for n in nodes:
        if n['type']=='FileInstance':
            sha=n['record'].get('sha256')
            for target in papers.get(sha,[]):
                links.append({'from_id':n['id'],'to_id':target,'rel_type':'SAME_SOURCE_BYTES',
                              'record_status':'byte-hash-match-not-admission','provenance':{'sha256':sha,'schema':SCHEMA}})
    return links
