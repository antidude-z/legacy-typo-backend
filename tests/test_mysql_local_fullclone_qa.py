import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.mysql_local_fullclone_qa import main, source_digest


class LocalFullcloneHarnessTests(unittest.TestCase):
    def test_confirmation_precedes_docker_and_output_creation(self):
        with tempfile.TemporaryDirectory() as directory:
            dump = Path(directory) / 'source.sql'
            dump.write_bytes(b'SELECT 1;')
            output = Path(directory) / 'results'
            with patch('sys.argv', ['qa', '--dump', str(dump), '--confirm', 'wrong', '--output', str(output)]), patch('scripts.mysql_local_fullclone_qa.docker') as docker:
                with self.assertRaises(SystemExit):
                    main()
            docker.assert_not_called()
            self.assertFalse(output.exists())

    def test_source_digest_reads_without_modification(self):
        with tempfile.TemporaryDirectory() as directory:
            dump = Path(directory) / 'source.sql'
            contents = b'-- historical dump\nSELECT 1;\n'
            dump.write_bytes(contents)
            self.assertEqual(source_digest(dump), hashlib.sha256(contents).hexdigest())
            self.assertEqual(dump.read_bytes(), contents)

    def test_existing_evidence_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            dump = Path(directory) / 'source.sql'
            dump.write_bytes(b'SELECT 1;')
            output = Path(directory) / 'results'
            output.mkdir()
            marker = output / 'summary.json'
            marker.write_bytes(b'original evidence')
            with patch('sys.argv', ['qa', '--dump', str(dump), '--confirm',
                       'RESET-typography_fullclone_test', '--output', str(output)]), patch('scripts.mysql_local_fullclone_qa.docker') as docker:
                with self.assertRaises(SystemExit):
                    main()
            docker.assert_not_called()
            self.assertEqual(marker.read_bytes(), b'original evidence')