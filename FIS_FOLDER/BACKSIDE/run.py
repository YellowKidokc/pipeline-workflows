"""FIS folder task: reuse the Drive Brain master and David-OS engines."""
import argparse
import importlib.util
import json
import os
import sys
from pathlib import Path

PACKET = Path(__file__).resolve().parents[1]
WORKFLOWS = PACKET.parent
OSV3 = Path(os.environ.get('DAVID_OS_ROOT', WORKFLOWS.parent/'David-OSv3'))
if importlib.util.find_spec('fastapi') is None:
    runtime = OSV3/'.venv/Scripts/python.exe'
    if runtime.exists() and Path(sys.executable).resolve() != runtime.resolve():
        import subprocess
        raise SystemExit(subprocess.call([str(runtime),str(Path(__file__).resolve()),*sys.argv[1:]]))
sys.path.insert(0,str(OSV3))

from folder_hub.service import FolderHub
from folder_hub.web import create_app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--home',type=Path,default=Path(os.environ.get('FIS_FOLDER_HOME',Path(os.environ.get('LOCALAPPDATA',Path.home()))/'David-OS/FIS_FOLDER')))
    sub = parser.add_subparsers(dest='command',required=True)
    init = sub.add_parser('init-pilot')
    init.add_argument('--root',type=Path,default=Path.home()/'Documents/faiththruphysics.com/10_VAULTS/01_Working/Canonical Rebuild')
    add = sub.add_parser('add-hub')
    add.add_argument('root');add.add_argument('--label',required=True);add.add_argument('--kind',choices=['folder','drive'],default='folder')
    serve = sub.add_parser('serve')
    serve.add_argument('--port',type=int,default=28280)
    serve.add_argument('--no-watch',action='store_true')
    sub.add_parser('status')
    scan = sub.add_parser('check');scan.add_argument('hub')
    args = parser.parse_args()
    if args.command == 'serve':
        # Reuse the existing master; no port reassignments and no legacy scanner invocation.
        source = WORKFLOWS/'FAST API/brain_server.py'
        spec = importlib.util.spec_from_file_location('fis_drive_brain',source)
        brain = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(brain)
        app = brain.build_app()
        app.mount('/fis',create_app(args.home,scheduled=False))
        # Mounted FastAPI lifespans do not start automatically. Own the scheduler here.
        import threading
        import uvicorn
        from fis.index import Store
        service = app.routes[-1].app.state.service
        stop = threading.Event()
        with Store.lock(service,'folder-hub-service'):
            if not args.no_watch:
                threading.Thread(target=service.watch,args=(stop,),daemon=True).start()
            try:
                uvicorn.run(app,host='127.0.0.1',port=args.port)
            finally:
                stop.set()
        return
    service = FolderHub(args.home)
    if args.command == 'init-pilot':
        value = service.add_hub(args.root,'Canonical Rebuild · pilot',hub_id='canonical-rebuild',registry_db=OSV3/'_data/registry.sqlite')
    elif args.command == 'add-hub':
        value = service.add_hub(args.root,args.label,kind=args.kind)
    elif args.command == 'check':
        value = service.command('scan',args.hub)
    else:
        value = service.state()
    print(json.dumps(value,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
