"""Public-seed recovery drill and deterministic research handoff; no live orchestration."""
import argparse
import hashlib
import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(LABS / p) for p in ('evidence', 'observatory', 'api')]
from registry import build, ROOT
from graph import project
from server import ResearchService, RequestError


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def inspect(db):
    if db.execute('PRAGMA integrity_check').fetchone()[0] != 'ok' or db.execute('PRAGMA foreign_key_check').fetchone():
        raise ValueError('Database integrity failed')
    db.row_factory = sqlite3.Row
    graph = project(db)
    return {'nodes': len(graph['nodes']), 'edges': len(graph['edges']),
            'graph_sha256': hashlib.sha256(json.dumps(graph, sort_keys=True, ensure_ascii=False).encode()).hexdigest()}


def recovery(directory):
    """Create a new directory only; verify backup and restore against the public seed."""
    root = Path(directory)
    root.mkdir()  # Existing files/directories are never overwritten.
    backup, restored = root/'backup.sqlite', root/'restored.sqlite'
    with closing(build(sqlite3.connect(':memory:'))) as original:
        expected = inspect(original)
        with closing(sqlite3.connect(backup)) as target:
            original.backup(target)
    checksum = digest(backup)
    with closing(sqlite3.connect(backup.resolve().as_uri()+'?mode=ro', uri=True)) as source:
        if digest(backup) != checksum or inspect(source) != expected:
            raise ValueError('Backup verification failed')
        with closing(sqlite3.connect(restored)) as target:
            source.backup(target)
    with closing(sqlite3.connect(restored.resolve().as_uri()+'?mode=ro', uri=True)) as db:
        if inspect(db) != expected:
            raise ValueError('Restore does not match source')
    receipt = {'scope': 'public seed only; local recovery exercise', 'seed_sha256': digest(ROOT/'seed.json'),
               'backup_sha256': checksum, 'restored_sha256': digest(restored), **expected,
               'result': 'restored logical graph matches source'}
    (root/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
    return receipt


def handoff(request):
    """Candidate local contract, not an ORQEVIA task, authorization or runtime receipt."""
    if not isinstance(request, dict) or set(request) != {'version', 'resource', 'params'} or type(request['version']) is not int or request['version'] != 1:
        raise ValueError('Invalid handoff envelope')
    resource, params = request['resource'], request['params']
    if not isinstance(resource, str) or resource not in ('claims', 'graph', 'experiment', 'observatory') or not isinstance(params, dict):
        raise ValueError('Unsupported resource or parameters')
    if len(params) > 3 or any(not isinstance(k, str) or not isinstance(v, str) or len(v) > 200 for k,v in params.items()):
        raise ValueError('Bounded string parameters required')
    from urllib.parse import urlencode
    route = '/v1/'+resource+('?' + urlencode(params) if params else '')
    result = ResearchService().dispatch(route)
    return {'version': 1, 'owner': 'sky-tablet', 'scope': 'public research; deterministic local evaluation',
            'seed_sha256': digest(ROOT/'seed.json'), 'resource': resource, 'result': result,
            'limitation': 'Not a live ORQEVIA integration, permission grant, scientific finding or production receipt.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    r = sub.add_parser('recover'); r.add_argument('directory', type=Path)
    h = sub.add_parser('handoff'); h.add_argument('request', help='JSON request object')
    args = parser.parse_args()
    try:
        output = recovery(args.directory) if args.command == 'recover' else handoff(json.loads(args.request))
        print(json.dumps(output, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, sqlite3.Error, RequestError) as exc:
        parser.error(str(exc))
