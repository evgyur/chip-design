# Original spherical media engine — `/design sphere`

Aliases: `/design sphere`, `/design шар`, `/design media-sphere`. Use for the original interactive spherical media wall from Peter Gostev's [C++ 3D Styles](https://cpp-3d-styles.petergostev.chatgpt.site/). This mode consumes the complete recovered original engine by default, not a visual reimplementation. It does not change the assigned project/runtime, redesign the host brand or deploy a site. Do not select it for an ordinary pricing/form/table task or a geographical globe/map.

## Exact-source contract

When the user asks to extract the source or preserve this sphere, use the whole original inline JavaScript, CSS, HTML interface and manifest. Do not replace it with a CSS3D approximation, tangent cards, a new motion engine or a screenshot. In particular preserve the pointermove-driven response without pressing a button, the deliberate hover dwell, spring lift and large video preview, curved surface projection, depth/shading, drag/inertia, zoom, shuffle, film atlas and native supported layouts. A passive auto-rotating gallery is not equivalent to pointer-follow, and a title tooltip or tiny scale effect is not the original hover enlargement.

The observed page has 630 entries. Its interactive sphere is JavaScript/WebGL2 with a Canvas2D fallback; C++ refers to the rendered studies, not the browser engine. Important source locators: `globeLayout`, `frameMap`, `ballStep`, `moveCamera`, `pointerUpdate`, `hoverAt`, `illuminate`, `updateHover`, `Surface`, vertex shader `globePoint`. Keep the original media/manifest structure when verifying parity; a generic three-field item list does not cover it.

## Recover and package

Use `scripts/extract-original-sphere.py` on a permitted complete HTML snapshot. It validates the original engine entrypoints and unique manifest IDs, preserves the application block, manifest and styles byte-for-byte, and records their SHA-256 values before/after. It adds the original asset base for relative URLs, removes only the unrelated Cloudflare edge challenge bootstrap, and selects the original browser-local bookmark mode by removing the source site's `data-personal` HTML flag. It does not invent an account API or reuse the source site's private account state.

```bash
python3 scripts/extract-original-sphere.py \
  --source /path/to/private/source.html \
  --output /path/to/private/original-sphere.html \
  --asset-base https://cpp-3d-styles.petergostev.chatgpt.site/
python3 -m unittest discover -s scripts -p 'test_sphere.py' -v
```

For this owner's retained reference, resolve `~/.hermes/design-resources/cpp-style-sphere/source.html`, `source-app.js` and `original-sphere.html` before downloading again. Keep populated original content outside the public source checkout and public reusable releases. If the private source is unavailable, fetch the exact authorized public URL and retain provenance; do not silently fall back to the old adaptation. The extractor and synthetic tests are portable; the upstream application/media are deliberately not committed here.

The output contains the whole application code but is a connected extraction, not an offline asset mirror: its original images, film atlases, clips and source downloads still resolve to the original HTTPS origin. State this plainly at delivery. An HTML file or a source ZIP alone does not establish a complete offline mirror. If an offline result is requested, inventory and retrieve the actual reachable dependencies, verify their bytes/hashes, map URLs locally and exercise the result with external HTTP(S) blocked. Do not fake offline success by replacing missing media with placeholders. Keep third-party source rights separate from the owner's authorization for private recovery: no explicit redistribution license was established; public access is not a license to publish the upstream application or artwork in our public repository/client releases.

## Integration boundary

Read the recovered original application, not only this guide, before adapting its data for an assigned project. Preserve the host's approved content/brand, native build pipeline and security boundaries. Use a scoped module/asset boundary or a same-owner embedded original document when appropriate; do not transplant global event handlers and DOM selectors blindly into a host application. Changing the catalog or embedding it in a host requires a fresh original-behavior check. Installing this mode is not application deployment or a claim that arbitrary customer data already conforms to the manifest. Permission to inspect/extract the public UI does not grant account login, cloud bookmarks or public republishing.

## Acceptance: test the actual delivered document

Open the generated HTML natively in the existing admitted browser, not just the original live URL and not an iframe pointed at that URL. Inspect desktop and phone pixels and verify the full manifest count. Move the pointer across the canvas with no mouse button pressed; measure the original pointer response on both sides. Hold over an actual foreground tile without clicking; require the original focused item, spring lift, visibly enlarged dimensions and playing preview. Then move away and require dismissal. Exercise drag without accidental navigation, wheel zoom and resize; preserve the original reduced-motion handling. Hash equality/static tests supplement this behavior check, never replace it. Record Canvas2D versus WebGL2 and emulation versus physical-device evidence accurately.

Capture a fresh screenshot and, for motion/fidelity feedback, a short real-browser recording showing pointer-follow and hover. A recording-only pointer dot may track actual pointer events; never ship it as application code. Close and verify only task-created tabs and capture resources. Deliver the actual HTML with a clear network-media note. Do not call a live-site redirect, source hash or a rewritten demo proof of a working extracted engine.

## Legacy lightweight adaptation — explicit opt-in only

`templates/media-sphere.js`, `templates/media-sphere.css`, `templates/media-sphere.LICENSE`, `scripts/build-sphere-demo.py` and `templates/media-sphere-demo.html` remain available only for an explicitly requested lightweight CSS3D adaptation, such as `/design sphere-lite`. Its synthetic offline demo and `MediaSphere.mount(...).destroy()` lifecycle are unchanged. It is not a byte-for-byte clone and is not the default `/design sphere` implementation. It lacks the original pointer-follow/large hover screening, curved WebGL mesh and streaming atlas. Do not hand it back as a repair for a user requesting the original. For this opt-in route only, external HTTP(S) blocked is the offline acceptance gate.
