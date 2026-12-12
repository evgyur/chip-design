"""Focused structural/geometry tests; browser acceptance remains a separate gate."""
import importlib.util
import json
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]

class SphereTests(unittest.TestCase):
    def test_exact_offline_artifact(self):
        page = (ROOT / 'templates/media-sphere-demo.html').read_text()
        for name in ['media-sphere.js', 'media-sphere.css', 'media-sphere.LICENSE']:
            self.assertIn((ROOT / 'templates' / name).read_text(), page)
        self.assertNotIn('<script src=', page)
        self.assertNotIn('<link rel="stylesheet"', page)
        self.assertIn('360 original demo cards', page)

    def test_all_supported_geometry_counts(self):
        script = """
const fs=require('fs'),vm=require('vm');const ctx={window:{}};vm.createContext(ctx);
vm.runInContext(fs.readFileSync(process.argv[1],'utf8'),ctx);
for(let n=0;n<=640;n++){
 const s=ctx.window.MediaSphere.seats(n);
 if(s.length!==n)throw Error('count '+n);
 for(const a of s){
  if(!Object.values(a).every(Number.isFinite)||a.width<=0||a.height<=0||Math.abs(a.latitude)>Math.PI/2)throw Error('invalid seat '+n);
 }
}
console.log('641 supported counts checked');
"""
        run = subprocess.run(['node', '-e', script, str(ROOT / 'templates/media-sphere.js')], text=True, capture_output=True, check=True)
        self.assertIn('641 supported counts checked', run.stdout)

    def test_route_and_rights_contract(self):
        body = (ROOT / 'SKILL.md').read_text()
        def validate(text):
            return all(needle in text for needle in ['`/design sphere`', 'references/media-sphere.md', 'templates/media-sphere.js', 'installing this mode does not deploy'])
        self.assertTrue(validate(body))
        self.assertFalse(validate(body.replace('references/media-sphere.md', 'missing-mode.md')))
        guide = (ROOT / 'references/media-sphere.md').read_text()
        for needle in ['No explicit redistribution license', 'not a byte-for-byte clone', 'reduced-motion', 'destroy()', 'external HTTP(S) blocked']:
            self.assertIn(needle, guide)
        for name in ['media-sphere.js','media-sphere.css','media-sphere-demo.html','media-sphere.LICENSE']:
            self.assertTrue((ROOT / 'templates' / name).is_file())

    def test_builder_asset_is_svg_not_network(self):
        spec = importlib.util.spec_from_file_location('sphere_builder', ROOT / 'scripts/build-sphere-demo.py')
        assert spec is not None and spec.loader is not None
        builder = importlib.util.module_from_spec(spec); spec.loader.exec_module(builder)
        self.assertTrue(builder.artwork(0).startswith('data:image/svg+xml;base64,'))
        self.assertEqual(len({builder.artwork(i) for i in range(48)}), 48)

if __name__ == '__main__':
    unittest.main()
