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
            return all(needle in text for needle in ['`/design sphere`', 'references/media-sphere.md', 'scripts/extract-original-sphere.py', 'Preserve pointer-follow without dragging', 'Only explicit `/design sphere-lite`', 'installing this mode does not deploy'])
        self.assertTrue(validate(body))
        self.assertFalse(validate(body.replace('references/media-sphere.md', 'missing-mode.md')))
        guide = (ROOT / 'references/media-sphere.md').read_text()
        self.assertFalse(validate(body.replace('Preserve pointer-follow without dragging', 'Cosmetic rotation only')))
        for needle in ['no explicit redistribution license', 'not a byte-for-byte clone', 'reduced-motion', 'destroy()', 'external HTTP(S) blocked', 'whole original inline JavaScript', 'connected extraction, not an offline asset mirror']:
            self.assertIn(needle, guide)
        for name in ['media-sphere.js','media-sphere.css','media-sphere-demo.html','media-sphere.LICENSE']:
            self.assertTrue((ROOT / 'templates' / name).is_file())

    def test_builder_asset_is_svg_not_network(self):
        spec = importlib.util.spec_from_file_location('sphere_builder', ROOT / 'scripts/build-sphere-demo.py')
        assert spec is not None and spec.loader is not None
        builder = importlib.util.module_from_spec(spec); spec.loader.exec_module(builder)
        self.assertTrue(builder.artwork(0).startswith('data:image/svg+xml;base64,'))
        self.assertEqual(len({builder.artwork(i) for i in range(48)}), 48)


class OriginalExtractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location('original_sphere', ROOT / 'scripts/extract-original-sphere.py')
        assert spec is not None and spec.loader is not None
        cls.extractor = importlib.util.module_from_spec(spec); spec.loader.exec_module(cls.extractor)

    def fixture(self):
        # Structural synthetic test fixture, never a delivered sphere implementation.
        app = self.extractor.APP_MARKER + ';\n' + '\n'.join([
            'function frameMap(){}', 'function illuminate(){}', "addEventListener('pointermove',()=>{});",
            'function moveCamera(){}', 'const surfaceData={};', 'function globePoint(){}', 'function updateHover(){}'])
        return '<!doctype html><html data-personal><head><style>body{color:red}</style></head><body><script id="manifest" type="application/json">[{"id":"01a"}]</script><script>'+app+'</script><script>window.__CF$cv$params={};</script></body></html>'

    def test_exact_engine_manifest_css(self):
        source = self.fixture()
        output, receipt = self.extractor.extract(source, 'https://example.test/')
        self.assertEqual(self.extractor.inspect(source), self.extractor.inspect(output))
        self.assertTrue(receipt['whole_engine_unchanged'])
        self.assertEqual(receipt['cards'], 1)
        self.assertNotIn('window.__CF$cv$params', output)
        self.assertNotIn('data-personal', output)
        self.assertIn('<base href="https://example.test/">', output)
        self.assertIn('network required', receipt['media'])

    def test_incomplete_engine_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Incomplete original engine'):
            self.extractor.extract(self.fixture().replace('function illuminate(){}',''), 'https://example.test/')

    def test_duplicate_manifest_ids_rejected(self):
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            self.extractor.inspect(self.fixture().replace('[{"id":"01a"}]','[{"id":"01a"},{"id":"01a"}]'))

    def test_existing_base_and_credential_url_rejected(self):
        with self.assertRaisesRegex(ValueError, 'existing base'):
            self.extractor.extract(self.fixture().replace('<head>','<head><base href="https://bad.test/">'), 'https://example.test/')
        with self.assertRaisesRegex(ValueError, 'credential-free'):
            self.extractor.extract(self.fixture(), 'https://user:pass@example.test/')

if __name__ == '__main__':
    unittest.main()
