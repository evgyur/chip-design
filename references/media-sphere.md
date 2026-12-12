# Spherical media gallery — `/design sphere`

Aliases: `/design sphere`, `/design шар`, `/design media-sphere`. Use for an interactive spherical wall of images, portfolio pieces, products or media. It is an optional presentation mode inside the existing design workflow, not a new brand, site generator, backend or renderer owner. Do not select it for an ordinary pricing/form/table task or a physical globe/map.

## Reference and rights

Visual reference: Peter Gostev's [C++ 3D Styles](https://cpp-3d-styles.petergostev.chatgpt.site/). The observed page contains 630 media entries and an inline JavaScript renderer. The site name describes the media studies; the interactive sphere itself is browser JavaScript, not a C++ library.

Observed source mechanics: latitude rings with longitude seats; perspective projection and back-side culling; per-card depth shading; a WebGL2 instanced 10×6 patch mesh so the pictures themselves curve; Canvas2D fallback; mild radial drift and spring response; pointer dragging, inertia and pinch/wheel zoom; texture arrays, bounded detail cache and video-atlas streaming. Source function names for subsequent reference inspection: `globeLayout`, `frameMap`, `basis`, `moveCamera`, `Surface`; shader helper `globePoint`. These are reference locators, not APIs of our component.

No explicit redistribution license was established for the upstream application or artwork. Public availability is not a license. Keep the recovered source private and separate from reusable/public packages; do not vendor its shader, application, manifest, clips or thumbnail atlases into a client's site without rights. The shipped component is an independently authored CSS3D adaptation of the visual idea, with original procedural demo imagery. It is not a byte-for-byte clone: the cards are planar tangent patches, not the upstream curved WebGL mesh; simultaneous video-atlas playback, search, bookmarking and the upstream's other layouts are not implemented. Do not call this exact visual or feature parity.

## Consume the actual implementation

Before implementing a sphere request, read `templates/media-sphere.js` and `templates/media-sphere.css`, not just this guide. Reuse these files within the assigned application and its native asset pipeline; do not rebuild another renderer from this description. Apply the project's approved tokens/content and preserve the primary Hallmark/brand authority. A mode-only request does not require redesigning a whole site or invoking a new landing strategy.

```html
<link rel="stylesheet" href="media-sphere.css">
<div id="portfolio"></div>
<script src="media-sphere.js"></script>
<script>
const gallery = MediaSphere.mount(document.getElementById('portfolio'), [
  {title: 'Project title', image: '/assets/project.webp', href: '/projects/one'}
], {label: 'Portfolio projects', onSelect(item, index) { /* optional host callback */ }});
// SPA/component cleanup: gallery.destroy();
</script>
```

API: `mount(host, items, options)` returns `pause()`, `play()`, `fit()`, `zoom(value)`, `getState()` and idempotent `destroy()`. Items: `title`, `image`, optional `href`. Selection opens a native dialog with a large image and optional real destination; no invented video playback or server interaction. Supply owned/licensed images and verified destinations, not sample assets from the reference. `onSelect` is a host integration point, not authorization for a protected action.

Up to 640 items per instance; use a filtered subset plus a complete native list for larger datasets. Do not silently drop records. Smaller collections still work but are not visually equivalent to a dense sphere. Use a normal grid/list when spherical density is unhelpful. Standard DOM APIs insert labels as text; unsafe protocols and malformed URLs are rejected. Caller data/URLs must still follow the host's CSP, asset policy and access controls. Load remote images only when the project authorizes those recipients. No dependencies, CDN, tracking, paid API, build tool or new service is required by this component.

CSS roles on `.media-sphere`: `--ms-bg`, `--ms-ink`, `--ms-accent`, `--ms-height`. Default sizing follows the host width and viewport height. Preserve contrast, focus outlines and stable controls. Drag rotates with release inertia; wheel/pinch zooms; hover shows the title and pauses idle camera rotation. Buttons: pause/play, zoom, fit and shuffle. Focus the stage for arrows, plus/minus, Home and Space. The separate complete item list provides keyboard/screen-reader selection without tabbing through off-screen cards. Reduced motion disables idle movement but preserves direct input; hidden pages stop scheduling frames. On SPA unmount call `destroy()` to release listeners, pointer state, observers, animation frames and modal state.

## Demo and acceptance

The checked-in `templates/media-sphere-demo.html` is standalone/offline and built from the same JS/CSS, not a second implementation. All artwork is synthetic original demo content, not a real portfolio. Rebuild after every module change:

```bash
python3 scripts/build-sphere-demo.py --output templates/media-sphere-demo.html
python3 -m unittest discover -s scripts -p 'test_sphere.py' -v
node --check templates/media-sphere.js
```

For user delivery, attach the standalone HTML and a freshly rendered preview. Tell the user to download and open the HTML in a browser; Telegram's preview does not run it. Do not substitute a screenshot for the interactive artifact. A mode installation is not an application deployment.

Exercise the actual generated file with external HTTP(S) blocked. Inspect desktop and phone pixels, test drag without accidental selection, front-card picking/dialog/Escape, wheel and native touch pinch, keyboard controls, all-item list, shuffle, resize, reduced-motion idle-frame stop, empty data, unsafe labels/links and teardown. Compare the rendered result with the supplied reference and report differences honestly. Record emulation versus physical-device evidence separately; syntax/static tests are not browser acceptance. Close and verify only task-created tabs and stop task-owned capture/listener resources.
