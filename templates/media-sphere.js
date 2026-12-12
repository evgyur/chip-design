/* Original reusable implementation, MIT. Visual reference: C++ 3D Styles by Peter Gostev.
   No upstream code or artwork is included. See references/media-sphere.md. */
(function (global) {
  'use strict';
  const TAU = Math.PI * 2;
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  function seats(count) {
    if (!count) return [];
    const rows = Math.max(1, Math.round(Math.sqrt(count * 1.35)));
    const weights = Array.from({length: rows}, (_, r) => Math.sin(Math.PI * (r + .5) / rows));
    const total = weights.reduce((a, b) => a + b, 0);
    const result = []; let sum = 0;
    weights.forEach((weight, row) => {
      sum += weight;
      const columns = Math.round(count * sum / total) - result.length;
      const latitude = Math.PI * ((row + .5) / rows - .5);
      for (let col = 0; col < columns; col++) {
        result.push({latitude, longitude: TAU * (col + (row % 2) * .5) / columns,
          width: TAU * Math.cos(latitude) / columns * .86, height: Math.PI / rows * .82});
      }
    });
    return result;
  }
  function mount(host, items, options = {}) {
    if (!(host instanceof HTMLElement)) throw new TypeError('Sphere host must be an HTMLElement');
    if (!Array.isArray(items)) throw new TypeError('Sphere items must be an array');
    if (items.length > 640) throw new RangeError('Use at most 640 items per sphere; use a filtered subset for larger catalogs');
    // Use DOM APIs, never interpolate customer strings into HTML or executable CSS.
    const safeURL = value => {
      if (!value) return null;
      try {
        const u = new URL(value, document.baseURI);
        return ['https:', 'http:', 'file:', 'blob:'].includes(u.protocol) ||
          u.protocol === 'data:' && /^data:image\//i.test(value) ? u.href : null;
      } catch {return null;}
    };
    const make = (tag, cls, text) => {
      const el = document.createElement(tag); if (cls) el.className = cls;
      if (text) el.textContent = text; return el;
    };
    const root = make('section', 'media-sphere'); root.setAttribute('aria-label', options.label || 'Media sphere');
    const stage = make('div', 'ms-stage'); stage.tabIndex = 0;
    stage.setAttribute('role', 'group'); stage.setAttribute('aria-label', 'Rotate with arrow keys. Plus or minus to zoom. Space to pause. Home to reset. Use the item list to select.');
    const world = make('div', 'ms-world'); world.setAttribute('aria-hidden', 'true'); stage.append(world);
    const toolbar = make('div', 'ms-toolbar'); toolbar.setAttribute('aria-label', 'Sphere controls');
    const pause = make('button', '', 'Pause'), minus = make('button', '', '−'), reset = make('button', '', 'Fit'), plus = make('button', '', '+');
    const shuffle = make('button', '', 'Shuffle');
    minus.setAttribute('aria-label', 'Zoom out'); plus.setAttribute('aria-label', 'Zoom in');
    for (const button of [pause, minus, reset, plus, shuffle]) {button.type = 'button'; toolbar.append(button);}
    const live = make('p', 'ms-caption', items.length ? 'Drag to rotate · Scroll or pinch to zoom' : 'No media');
    live.setAttribute('aria-live', 'polite');
    const details = make('details', 'ms-index'), summary = make('summary', '', `All items (${items.length})`), list = make('div', 'ms-list');
    details.append(summary, list);
    const dialog = make('dialog', 'ms-dialog'), close = make('button', 'ms-close', 'Close'); close.type = 'button';
    const preview = make('img', 'ms-preview'), title = make('h2'), destination = make('a', '', 'Open item ↗');
    preview.alt = ''; destination.rel = 'noopener noreferrer'; destination.target = '_blank';
    dialog.append(close, preview, title, destination);
    stage.append(live, toolbar); root.append(stage, details, dialog); host.append(root);
    const disposers = [];
    const on = (el, event, fn, config) => {el.addEventListener(event, fn, config);disposers.push(() => el.removeEventListener(event, fn, config));};
    const media = matchMedia('(prefers-reduced-motion: reduce)');
    let destroyed = false, paused = media.matches, hidden = document.hidden, frame = 0, last = 0;
    let yaw = .18, pitch = -.09, vx = 0, vy = 0, zoom = 1, radius = 150;
    let hover = -1, phase = 0, drag = null, pinch = 0, moved = false;
    const points = new Map(), cards = [], arrangement = seats(items.length);
    function select(index) {
      const item = items[index]; if (!item) return;
      title.textContent = item.title || `Item ${index + 1}`;
      const image = safeURL(item.image); preview.hidden = !image;
      if (image) preview.src = image; else preview.removeAttribute('src');
      const href = safeURL(item.href); destination.hidden = !href;
      if (href) destination.href = href; else destination.removeAttribute('href');
      dialog.showModal(); options.onSelect?.(item, index); request();
    }
    items.forEach((item, index) => {
      const card = make('div', 'ms-card'); card.dataset.index = index;
      const image = make('img'); image.alt = ''; image.draggable = false;
      const url = safeURL(item.image); if (url) image.src = url;
      card.append(image); world.append(card); cards.push(card);
      const button = make('button', '', item.title || `Item ${index + 1}`); button.type = 'button';
      on(button, 'click', () => select(index)); list.append(button);
    });
    function syncPause() {pause.textContent = paused ? 'Play' : 'Pause';pause.setAttribute('aria-pressed', String(paused));}
    function request() {if (!destroyed && !hidden && !frame) frame = requestAnimationFrame(draw);}
    function draw(now) {
      frame = 0; if (destroyed || hidden) return;
      const dt = last ? Math.min((now - last) / 1000, .04) : 0; last = now;
      const moving = !paused && !media.matches && !dialog.open;
      if (moving) {
        phase += dt;
        if (!points.size && hover < 0) {yaw += (.055 + vx) * dt; pitch = clamp(pitch + vy * dt, -1.35, 1.35);}
        vx *= Math.exp(-4.3 * dt); vy *= Math.exp(-4.3 * dt);
      } else vx = vy = 0;
      stage.style.perspective = `${radius * 3.8}px`;
      const sy = Math.sin(yaw), cy = Math.cos(yaw), sp = Math.sin(pitch), cp = Math.cos(pitch);
      cards.forEach((card, index) => {
        const seat = arrangement[index], lat = seat.latitude, lon = seat.longitude;
        const cl = Math.cos(lat), nx = Math.sin(lon) * cl, ny = Math.sin(lat), nz = Math.cos(lon) * cl;
        const z1 = -nx * sy + nz * cy;
        const depth = ny * sp + z1 * cp;
        const wobble = moving ? Math.sin(phase * .7 + index * 1.73) * .024 + Math.cos(phase * 1.1 + index) * .009 : 0;
        const r = radius * zoom * (1 + wobble);
        card.style.width = `${seat.width * radius * zoom}px`;
        card.style.height = `${seat.height * radius * zoom}px`;
        card.style.transform = `translate(-50%,-50%) rotateX(${pitch}rad) rotateY(${yaw}rad) translate3d(${nx*r}px,${ny*r}px,${nz*r}px) rotateY(${lon}rad) rotateX(${-lat}rad) scale(${hover === index ? 1.16 : 1})`;
        card.style.visibility = depth > .18 ? 'visible' : 'hidden';
        card.style.filter = `brightness(${.48 + .52 * Math.max(0, depth)})`;
        card.style.opacity = String(clamp((depth - .18) / .2, 0, 1));
      });
      root.dataset.yaw = yaw.toFixed(5);root.dataset.zoom = zoom.toFixed(3);root.dataset.frames = String(Number(root.dataset.frames || 0) + 1);
      if (moving) request();
    }
    const resize = new ResizeObserver(() => {
      const r = stage.getBoundingClientRect();radius = Math.max(40, Math.min(r.width * .405, r.height * .405)); request();
    });resize.observe(stage);
    function setPaused(value) {paused = value;last = 0;syncPause();request();}
    function setZoom(value) {zoom = clamp(value, .65, 2.2);request();}
    function fit() {yaw = .18;pitch = -.09;vx = vy = 0;zoom = 1;request();}
    on(pause, 'click', () => setPaused(!paused));on(plus, 'click', () => setZoom(zoom * 1.15));
    on(minus, 'click', () => setZoom(zoom / 1.15));on(reset, 'click', fit);
    on(shuffle, 'click', () => {
      for (let i = arrangement.length - 1; i > 0; i--) {const j = Math.floor(Math.random() * (i + 1));[arrangement[i], arrangement[j]] = [arrangement[j], arrangement[i]];}
      request();
    });
    on(close, 'click', () => dialog.close());on(dialog, 'close', () => {last = 0;stage.focus({preventScroll: true});request();});
    const gap = () => {const a = [...points.values()];return a.length === 2 ? Math.hypot(a[0].x-a[1].x, a[0].y-a[1].y) : 0;};
    on(stage, 'pointerdown', e => {
      if (e.target.closest('button,a') || e.pointerType === 'mouse' && e.button !== 0) return;
      points.set(e.pointerId, {x:e.clientX,y:e.clientY}); stage.setPointerCapture(e.pointerId);
      if (points.size === 1) {drag={x:e.clientX,y:e.clientY,time:e.timeStamp,target:e.target.closest('.ms-card')};moved=false;}
      if (points.size === 2) {pinch=gap();moved=true;}
      hover=-1;vx=vy=0; stage.classList.add('ms-dragging');request();
    });
    on(stage, 'pointermove', e => {
      if (!points.has(e.pointerId)) {
        const card=e.target.closest('.ms-card');const next=card ? Number(card.dataset.index) : -1;
        if (next !== hover) {hover=next;live.textContent=next < 0 ? 'Drag to rotate · Scroll or pinch to zoom' : items[next].title || `Item ${next+1}`;request();}return;
      }
      const previous=points.get(e.pointerId); points.set(e.pointerId,{x:e.clientX,y:e.clientY});
      if (points.size === 2) {const g=gap();if(pinch>0)setZoom(zoom*g/pinch);pinch=g;return;}
      if (drag) {
        const dx=e.clientX-previous.x,dy=e.clientY-previous.y;
        if (Math.hypot(e.clientX-drag.x,e.clientY-drag.y)>5) moved=true;
        yaw+=dx*.005;pitch=clamp(pitch-dy*.005,-1.35,1.35);
        const dt=Math.max(.008,(e.timeStamp-drag.time)/1000);vx=clamp(dx*.005/dt,-3,3);vy=clamp(-dy*.005/dt,-3,3);drag.time=e.timeStamp;request();
      }
    });
    function end(e) {
      if (!points.has(e.pointerId)) return;
      const click=points.size===1&&!moved&&drag?.target&&e.type==='pointerup';
      const selected=drag?.target;points.delete(e.pointerId);
      if(stage.hasPointerCapture(e.pointerId))stage.releasePointerCapture(e.pointerId);
      if (!points.size) {drag=null;pinch=0;stage.classList.remove('ms-dragging');if(click)select(Number(selected.dataset.index));}
      else {moved=true;drag=null;}request();
    }
    for (const name of ['pointerup','pointercancel','lostpointercapture']) on(stage,name,end);
    on(stage,'pointerleave',()=>{hover=-1;request();});
    on(stage,'wheel',e=>{e.preventDefault();setZoom(zoom*Math.exp(-clamp(e.deltaY,-150,150)*.002));},{passive:false});
    on(stage,'keydown',e=>{
      if (e.target !== stage) return;
      const commands={ArrowLeft:()=>{yaw-=.14;},ArrowRight:()=>{yaw+=.14;},ArrowUp:()=>{pitch=clamp(pitch+.12,-1.35,1.35);},ArrowDown:()=>{pitch=clamp(pitch-.12,-1.35,1.35);},'+':()=>setZoom(zoom*1.15),'=':()=>setZoom(zoom*1.15),'-':()=>setZoom(zoom/1.15),' ':()=>setPaused(!paused),Home:fit};
      if(commands[e.key]){e.preventDefault();commands[e.key]();request();}
    });
    on(media,'change',()=>{if(media.matches)setPaused(true);request();});
    on(document,'visibilitychange',()=>{hidden=document.hidden;last=0;if(hidden){cancelAnimationFrame(frame);frame=0;}else request();});
    syncPause();request();
    return {pause:()=>setPaused(true),play:()=>setPaused(false),fit,zoom:setZoom,
      destroy(){if(destroyed)return;destroyed=true;cancelAnimationFrame(frame);resize.disconnect();disposers.forEach(fn=>fn());points.clear();if(dialog.open)dialog.close();root.remove();},
      getState:()=>({yaw,pitch,zoom,paused,reducedMotion:media.matches,items:items.length,destroyed})};
  }
  global.MediaSphere=Object.freeze({mount,seats});
})(window);
