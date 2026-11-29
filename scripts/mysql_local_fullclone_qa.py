"""Local-only historical import QA in an owned disposable MySQL Docker container.

No Compose services, remote hosts or working database credentials are used.
The original dump is mounted read-only; only clone-scoped credentials import it.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import time
from uuid import uuid4

from sqlalchemy import create_engine, text

from app.mysql_test_guard import verify_test_database
from app.schema_inventory import dump_schema

TARGET = 'typography_fullclone_test'
CONFIRMATION = 'RESET-typography_fullclone_test'


def docker(*args, **kwargs):
    return subprocess.run(['docker', *args], check=True, **kwargs)


def source_digest(path):
    with path.open('rb') as source:
        return hashlib.file_digest(source, 'sha256').hexdigest()


def snapshot(engine, columns):
    """Hash every original column/row, independent of DDL order and decimal scale.

    Only aggregate hashes/counts are emitted: never customer, credential or order
    contents. Original zero dates and NULL remain distinct. New columns excluded.
    """
    result = {}
    quote = engine.dialect.identifier_preparer.quote
    with engine.connect() as connection:
        for table, names in sorted(columns.items()):
            types = dict(connection.execute(text(
                'SELECT COLUMN_NAME, DATA_TYPE FROM information_schema.COLUMNS '
                'WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=:table'), {'table': table}).all())
            fields = []
            for name in names:
                field = quote(name)
                if types[name] in {'decimal', 'int', 'bigint', 'tinyint', 'smallint', 'mediumint'}:
                    field = f'CAST({field} AS DECIMAL(65,10))'
                fields.append(field)
            query = f'SELECT SHA2(CAST(JSON_ARRAY({",".join(fields)}) AS CHAR),256) FROM {quote(table)}'
            # Sorting hashes rather than source rows also handles tables without PK.
            hashes = sorted(connection.execution_options(stream_results=True).scalars(text(query)))
            digest = hashlib.sha256()
            for value in hashes:
                digest.update(value.encode('ascii'))
            result[table] = {'rows': len(hashes), 'sha256': digest.hexdigest()}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dump', type=Path, required=True)
    parser.add_argument('--confirm', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.confirm != CONFIRMATION or not args.dump.is_file():
        parser.error('Existing dump and explicit dedicated-clone reset confirmation required')
    if args.output.exists():
        parser.error('Use a new output directory; previous evidence is never overwritten')
    args.output.mkdir(parents=True)
    backend = Path(__file__).resolve().parents[1]
    name = 'typography-local-fullclone-' + uuid4().hex[:12]
    password = secrets.token_hex(24)
    env = {**os.environ, 'MYSQL_ROOT_PASSWORD': secrets.token_hex(24),
           'MYSQL_DATABASE': TARGET, 'MYSQL_USER': 'localqa', 'MYSQL_PASSWORD': password}
    report = {'database': TARGET, 'scope': 'owned local Docker only', 'successful': False}
    engine = None
    before_hash = source_digest(args.dump)
    report['dump_sha256_before'] = before_hash
    try:
        print('Starting owned local MySQL container', flush=True)
        docker('run', '-d', '--name', name, '--tmpfs', '/var/lib/mysql',
               '-p', '127.0.0.1::3306', '-e', 'MYSQL_ROOT_PASSWORD', '-e', 'MYSQL_DATABASE',
               '-e', 'MYSQL_USER', '-e', 'MYSQL_PASSWORD', '--mount',
               f'type=bind,source={args.dump.resolve()},target=/dump.sql,readonly',
               'mysql:8.0', stdout=subprocess.DEVNULL, env=env)
        info = json.loads(docker('inspect', name, capture_output=True, text=True).stdout)[0]
        port = info['NetworkSettings']['Ports']['3306/tcp'][0]['HostPort']
        url = f'mysql+pymysql://localqa:{password}@127.0.0.1:{port}/{TARGET}'
        deadline = time.monotonic() + 180
        while True:
            try:
                verify_test_database(url, 'sqlite://')
                break
            except Exception:
                if time.monotonic() > deadline:
                    raise RuntimeError('Owned MySQL startup/guard timed out') from None
                time.sleep(2)
        report['restricted_grants_verified'] = True
        print('Importing read-only original dump with clone-only grants', flush=True)
        docker('exec', name, 'sh', '-c',
               'MYSQL_PWD="$MYSQL_PASSWORD" mysql -ulocalqa typography_fullclone_test < /dump.sql',
               stdout=subprocess.DEVNULL, timeout=600)
        engine = create_engine(url)
        columns = dump_schema(args.dump)
        baseline = snapshot(engine, columns)
        (args.output / 'imported.json').write_text(json.dumps(baseline, indent=2) + '\n')
        expected = json.loads((backend / 'docs/dump-reconciliation.json').read_text())['row_counts']
        report['import_counts_match_recorded_source'] = all(
            baseline[table]['rows'] == expected.get(table, 0) for table in columns)
        if not report['import_counts_match_recorded_source']:
            raise RuntimeError('Imported counts differ from recorded source inventory')
        from app.schema import apply_migrations
        report['migrations_applied'] = apply_migrations(engine)
        upgraded = snapshot(engine, columns)
        (args.output / 'upgraded.json').write_text(json.dumps(upgraded, indent=2) + '\n')
        report['original_columns_preserved'] = baseline == upgraded
        if not report['original_columns_preserved']:
            report['changed_tables'] = [table for table in baseline if baseline[table] != upgraded[table]]
            raise RuntimeError('Compatibility upgrade changed original stored values')
        report['repeat_migrations'] = apply_migrations(engine)
        report['repeat_upgrade_unchanged'] = snapshot(engine, columns) == upgraded
        if report['repeat_migrations'] or not report['repeat_upgrade_unchanged']:
            raise RuntimeError('Repeated migration changed source values or reapplied versions')
        from app.bootstrap import initialize_database
        initialize_database(engine)
        initialize_database(engine)
        initialized = snapshot(engine, columns)
        # Bootstrap may add catalog/permission definitions but must not change
        # accounts, role grants, historical orders, money or paid snapshots.
        protected = ('users', 'roles', 'role_permissions', 'orders', 'blanks',
                     'bills', 'payments', 'payrolls', 'payroll_orders', 'prices')
        report['bootstrap_protected_tables_unchanged'] = all(
            initialized[table] == upgraded[table] for table in protected)
        if not report['bootstrap_protected_tables_unchanged']:
            raise RuntimeError('Bootstrap changed protected historical tables')
        with engine.connect() as connection:
            report['engines'] = dict(connection.execute(text(
                'SELECT TABLE_NAME, ENGINE FROM information_schema.TABLES WHERE TABLE_SCHEMA=DATABASE()')).all())
        print('Import and upgrade reconciliation passed; running historical regression suite', flush=True)
        test_env = {**os.environ, 'MYSQL_TEST_URL': url, 'DATABASE_URL': 'sqlite://',
                    'APP_ENV': 'development'}
        with (args.output / 'tests.log').open('w', encoding='utf-8') as log:
            completed = subprocess.run([sys.executable, '-W', 'error', '-m', 'app.run_mysql_tests',
                '--report', str((args.output / 'tests.json').resolve())], cwd=backend,
                env=test_env, stdout=log, stderr=subprocess.STDOUT, timeout=600)
        report['suite_exit_code'] = completed.returncode
        report['successful'] = completed.returncode == 0
    finally:
        if engine is not None:
            engine.dispose()
        cleanup = subprocess.run(['docker', 'rm', '-f', name], stdout=subprocess.DEVNULL)
        report['container_removed'] = cleanup.returncode == 0
        report['dump_sha256_after'] = source_digest(args.dump)
        report['source_unchanged'] = report['dump_sha256_after'] == before_hash
        report['successful'] = report['successful'] and report['source_unchanged'] and report['container_removed']
        (args.output / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report), flush=True)
    return 0 if report['successful'] else 1


if __name__ == '__main__':
    raise SystemExit(main())