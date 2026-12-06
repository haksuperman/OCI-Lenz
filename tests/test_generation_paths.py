"""One architecture page and its information index through the public CLI."""
import io
import json
import os
import subprocess
from datetime import date
from pathlib import Path
import tempfile
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch
import xml.etree.ElementTree as E
from oci_lenz.model import sample
from oci_lenz.display import prepare_display
from oci_lenz.architecture import make_scene, seed_plan
from oci_lenz.draw import architecture_filename, render, validate
from oci_lenz.cli import main


class GenerationPathTests(unittest.TestCase):
    def test_overview_builds_no_discarded_vcn_pages(self):
        scene=make_scene(prepare_display(sample('overview')),view='overview')
        self.assertEqual(len(E.fromstring(scene['xml']).findall('diagram')),1)

    def test_default_library_render_matches_cli_architecture_mode(self):
        snapshot=prepare_display(sample('overview'))
        xml=render(snapshot)
        self.assertEqual(xml,render(snapshot,style='architecture'))
        self.assertEqual([p.get('id') for p in E.fromstring(xml)],['region','information-index'])
        validate(xml,snapshot)

    def test_retired_styles_are_rejected_before_files_or_model_calls(self):
        for style in ('inventory','service-map'):
            argv=['oci-lenz','draw','--snapshot','unused','--output','unused','--style',style]
            with self.subTest(style=style),patch.object(sys,'argv',argv),redirect_stderr(io.StringIO()),patch('oci_lenz.cli.skill_layout') as model:
                with self.assertRaises(SystemExit) as failure:main()
                self.assertEqual(failure.exception.code,2)
                model.assert_not_called()
            with self.assertRaises(ValueError):render(sample(),style=style)

    def test_retired_detail_pages_flag_is_rejected_before_creating_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'out'
            argv=['oci-lenz','draw','--snapshot','unused','--output',str(out),'--detail-pages']
            with patch.object(sys,'argv',argv),redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as failure:main()
            self.assertEqual(failure.exception.code,2)
            self.assertFalse(out.exists())

    def test_multi_region_diagnostic_xml_replays_across_processes(self):
        script = (
            'from oci_lenz.display import prepare_display\n'
            'from oci_lenz.draw import render\n'
            'from oci_lenz.model import sample\n'
            'print(render(prepare_display(sample("multi-region"))))\n'
        )
        results = [
            subprocess.check_output([sys.executable, '-c', script], env={**os.environ, 'PYTHONHASHSEED': seed})
            for seed in ('1', '2')
        ]
        self.assertTrue(results[0] == results[1])

    def test_saved_layout_with_legacy_detail_geometry_replays_overview(self):
        snapshot=prepare_display(sample('overview'))
        plan={'version':3,'overview':seed_plan(make_scene(snapshot))}
        original=render(snapshot,plan)
        plan['detail']={'provider':'codex','placements':[]}
        self.assertEqual(render(snapshot,plan),original)

    def test_long_multibyte_tenancy_is_truncated_at_a_character_boundary(self):
        snapshot=sample()
        snapshot['scope']['tenancy_name']='가'*100
        name=architecture_filename(snapshot)
        self.assertLessEqual(len(name.encode('utf-8')),255)
        self.assertRegex(name,r'^가+_architecture_[0-9]{8}\.drawio$')

    def test_cli_names_diagram_pair_and_preserves_only_index_png(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name, redact, expected in (
                ('Example:/테넌시', False, 'Example__테넌시'),
                (None, False, 'unknown-tenancy'),
                ('Example-tenancy', True, 'redacted-tenancy'),
                ('CON.example', False, '_CON.example'),
            ):
                with self.subTest(name=name,redact=redact):
                    snapshot=sample('overview')
                    snapshot['scope']['tenancy_name']=name
                    source=root/'snapshot.json'
                    source.write_text(json.dumps(snapshot))
                    out=root/expected
                    args=['oci-lenz','draw','--snapshot',str(source),'--output',str(out),'--no-ai']
                    if redact:args.append('--redact')
                    def write_png(cmd,**kwargs):
                        Path(cmd[cmd.index('-o')+1]).write_bytes(b'\x89PNG\r\n\x1a\n')
                    with patch.object(sys,'argv',args), patch('oci_lenz.draw.date',create=True) as clock, \
                         patch('oci_lenz.draw.find_drawio',return_value='synthetic-drawio'), \
                         patch('oci_lenz.draw.subprocess.run',side_effect=write_png), \
                         redirect_stdout(io.StringIO()) as printed, redirect_stderr(io.StringIO()):
                        clock.today.return_value=date(2026,12,9)
                        main()
                    stem=expected+'_architecture_20261209'
                    drawio=out/(stem+'.drawio')
                    self.assertEqual(Path(printed.getvalue().strip()),drawio.resolve())
                    self.assertEqual([p.get('id') for p in E.parse(drawio).getroot()],['region','information-index'])
                    self.assertEqual({p.name for p in out.glob('*.png')},{stem+'.png','information-index.png'})
                    self.assertEqual(json.loads((out/'validation.json').read_text())['architecture_file'],drawio.name)
