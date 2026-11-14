import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest

BRIDGE=Path(__file__).resolve().parents[1]
OS_ROOT=Path(os.environ.get('DAVID_OS_ROOT','D:/GitHub/David-OSv3'))
sys.path.insert(0,str(OS_ROOT))
sys.path.insert(0,str(BRIDGE))
from engine import registry
import bridge_runtime as runtime


@pytest.fixture
def inputs(tmp_path):
    source=tmp_path/'inputs'
    pilot=source/'pilot'
    pilot.mkdir(parents=True)
    (pilot/'paper.md').write_text('# Grace\nAn actual source about Grace.',encoding='utf-8')
    (pilot/'other.md').write_text('# Other\nAn independent document.',encoding='utf-8')
    db=source/'registry.sqlite'
    registry.scan([pilot],db,output=tmp_path/'exports')
    legacy=source/'legacy.sqlite'
    columns=['paper_id','source_sha256','clean_title','chapter','series','domain','content_type','paper_rating',
             'governing_question','one_sentence_finding','evd_support','evd_counter','evd_balance','truth_predicates_count',
             'semantic_provider','semantic_model','processed_date']
    with sqlite3.connect(legacy) as con:
        con.execute('PRAGMA journal_mode=WAL')
        con.execute('CREATE TABLE papers('+','.join(c+' TEXT' for c in columns)+')')
        numeric={'paper_rating','evd_support','evd_counter','evd_balance','truth_predicates_count'}
        con.execute('INSERT INTO papers VALUES('+','.join('?' for _ in columns)+')',tuple('P1' if c=='paper_id' else None if c in numeric else 'legacy' for c in columns))
        con.execute('CREATE TABLE truth_predicates(id INTEGER PRIMARY KEY,paper_id TEXT,predicate_num TEXT,predicate_text TEXT,modality TEXT,warrant TEXT,formal_notation TEXT)')
        con.executemany('INSERT INTO truth_predicates VALUES(?,?,?,?,?,?,?)',[(1,'P1','P1','Grace is given','asserted','',''),(2,'P1','P1','Grace is not earned','not','','')])
    axiom=source/'axioms.js'
    axiom.write_text('window.ALL_CANONICAL_AXIOM_NODES = '+json.dumps([{'identity':{'canonical_id':'AX1','status':'candidate'},'meaning_block':{'formal_definition':'Grace is Gift'}}])+';',encoding='utf-8')
    env=dict(os.environ,COCO_HOME=str(tmp_path/'owned'),THEOPHYSICS_DB=str(legacy),REGISTRY_DB=str(db),PILOT_ROOT=str(pilot),AXIOM_NODES_JS=str(axiom),PYTHONUTF8='1')
    return env,pilot,db,legacy,axiom


def run(env,success=True):
    result=subprocess.run([sys.executable,str(BRIDGE/'main.py')],env=env,capture_output=True,text=True,encoding='utf-8',timeout=60)
    assert (result.returncode==0)==success,result.stdout+result.stderr
    return Path(env['COCO_HOME'])


def nodes(home):
    return json.loads((home/'output/nodes.json').read_text(encoding='utf-8'))


def test_incremental_wal_metadata_axiom_and_source_changes(inputs):
    env,pilot,db,legacy,axiom=inputs
    before={p.name:p.read_bytes() for p in pilot.iterdir()}
    home=run(env)
    first=(home/'output/nodes.json').read_bytes()
    extraction=(home/'extractions.jsonl').read_text().splitlines()
    assert len(extraction)==2
    assert len({n['id'] for n in nodes(home)})==len(nodes(home))
    assert json.loads((home/'output/manifest.json').read_text())['exact_source_links']==0
    run(env)
    assert (home/'output/nodes.json').read_bytes()==first
    assert (home/'extractions.jsonl').read_text().splitlines()==extraction
    registry.scan([pilot],db,output=Path(env['COCO_HOME'])/'inventory-export')
    run(env)
    assert (home/'output/nodes.json').read_bytes()==first
    assert (home/'extractions.jsonl').read_text().splitlines()==extraction
    with sqlite3.connect(db) as con:
        con.execute("UPDATE works SET published=1 WHERE work_id='W000001'")
    run(env)
    assert any(n['type']=='Work' and n['record']['published']==1 for n in nodes(home))
    assert (home/'extractions.jsonl').read_text().splitlines()==extraction
    # Hold writer connection open so committed change remains in WAL.
    con=sqlite3.connect(legacy)
    con.execute('PRAGMA journal_mode=WAL')
    con.execute("UPDATE papers SET clean_title='WAL_EDIT'")
    con.commit()
    run(env)
    assert any(n.get('title')=='WAL_EDIT' for n in nodes(home))
    con.close()
    axiom.write_text('window.ALL_CANONICAL_AXIOM_NODES = '+json.dumps([{'identity':{'canonical_id':'AX2'},'meaning_block':{}}])+';',encoding='utf-8')
    run(env)
    assert any(n.get('source_id')=='AX2' for n in nodes(home))
    (pilot/'paper.md').write_text('# Grace\nA revised source.',encoding='utf-8')
    stable=(home/'output/nodes.json').read_bytes()
    run(env,success=False)
    assert (home/'output/nodes.json').read_bytes()==stable
    registry.scan([pilot],db,output=Path(env['COCO_HOME'])/'inventory-export')
    run(env)
    assert len((home/'extractions.jsonl').read_text().splitlines())==3
    assert any(n['type']=='SourceText' and 'revised' in n['record']['text'] for n in nodes(home))
    assert before['other.md']==(pilot/'other.md').read_bytes()
    with sqlite3.connect(db) as con:
        con.execute("UPDATE files SET present=0 WHERE path=?",(str(pilot/'other.md'),))
    run(env)
    assert any(n['type']=='FileInstance' and n['record_status']=='missing-path' for n in nodes(home))
    assert (pilot/'other.md').exists()


def test_failed_extraction_holds_targets(inputs):
    env,pilot,db,legacy,axiom=inputs
    home=run(env)
    stable=(home/'output/nodes.json').read_bytes()
    with sqlite3.connect(db) as con:con.execute("UPDATE files SET readable='failed'")
    run(env,success=False)
    assert (home/'output/nodes.json').read_bytes()==stable


def test_partial_axiom_input_fails_without_replacing_targets(inputs):
    env,pilot,db,legacy,axiom=inputs
    home=run(env)
    stable=(home/'output/nodes.json').read_bytes()
    axiom.write_text('window.ALL_CANONICAL_AXIOM_NODES = [',encoding='utf-8')
    run(env,success=False)
    assert (home/'output/nodes.json').read_bytes()==stable


def test_metadata_rulings_preserved_and_no_canon_approval(inputs):
    env,pilot,db,legacy,axiom=inputs
    registry.set_record_type(db,'W000001','index',ruled_by='David',reason='Fixture ruling')
    home=run(env)
    assert any(n['type']=='Index' and n['record_status']=='human-record-type-ruling' for n in nodes(home))
    assert any(n['type']=='Version' and n['record']['nabla']['status']=='not_applicable' for n in nodes(home))
    assert all(n['record'].get('canon_status') is None for n in nodes(home) if n['type']=='Work')


def test_validation_and_owned_output_guards(tmp_path,monkeypatch):
    with pytest.raises(ValueError,match='Duplicate'):
        runtime.validate([{'id':'x'},{'id':'x'}],[])
    with pytest.raises(ValueError,match='Dangling'):
        runtime.validate([{'id':'x'}],[{'from_id':'x','to_id':'missing'}])
    unknown=tmp_path/'existing'
    unknown.mkdir()
    (unknown/'keep.txt').write_text('keep')
    monkeypatch.setenv('COCO_HOME',str(unknown))
    with pytest.raises(ValueError,match='non-owned'):
        runtime.owned_home()
    assert (unknown/'keep.txt').read_text()=='keep'
