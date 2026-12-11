// Panggung LIVE Bolo: 3D langsung, lip-sync dari suara, kamera otomatis. Koordinat dunia = Blender (z ke atas), diputar sekali di W.
import * as THREE from 'three';
import { GLTFLoader } from '/lib/GLTFLoader.js';
import { RoomEnvironment } from '/lib/RoomEnvironment.js';
const $ = s => document.querySelector(s), rnd = (a, b) => a + Math.random() * (b - a), pick = a => a[Math.random() * a.length | 0], tidur = s => new Promise(r => setTimeout(r, s * 1000));
const layar = $('#layar'), UJI = location.search.includes('siaran') ? 0 : 64;   // ?siaran = tanpa kotak uji
if (!UJI) $('#uji').remove(); else {
  const kirim = (u, d) => fetch(u, { method: 'POST', body: JSON.stringify(d) }).then(r => r.json()).then(r => r.hasil), t = $('#ut'), kabar = x => { t.placeholder = x; };
  $('#uji').onsubmit = async e => { e.preventDefault(); const v = t.value.trim(); if (!v) return; t.value = ''; kabar('Mengirim...'); const r = await kirim('/api/komentar', { nama: $('#un').value, teks: v }).catch(() => 'server mati'); kabar(r == 'masuk' ? 'Terkirim. Tulis lagi...' : 'Tidak masuk: ' + r); };
  $('#ug').onchange = async e => { const j = e.target.value; e.target.value = ''; if (j) kabar('Gift: ' + await kirim('/api/gift', { nama: $('#un').value, hadiah: j }).catch(() => 'server mati')); };
}
function pas() { const k = Math.min(document.documentElement.clientWidth / 1080, (document.documentElement.clientHeight - UJI) / 1920); layar.style.top = `calc(50% - ${UJI / 2}px)`; layar.style.transform = `scale(${k}) translate(-50%,-50%)`; }
addEventListener('resize', pas); setInterval(pas, 500); pas();

// ---------- dunia
const R = new THREE.WebGLRenderer({ canvas: $('#c'), antialias: true, powerPreference: 'high-performance' }); R.setSize(1080, 1920, false);
R.toneMapping = THREE.LinearToneMapping; R.toneMappingExposure = .8; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
const sc = new THREE.Scene(); sc.background = new THREE.Color('#b9a3ec'); sc.environment = new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(R), .04).texture;
const W = new THREE.Group(); W.rotation.x = -Math.PI / 2; sc.add(W);
const P = (x, y, z) => new THREE.Vector3(x, z, -y);                     // Blender -> three
function setEnv(o, v) { o.traverse(m => { if (m.material) m.material.envMapIntensity = v; }); }
const key = new THREE.DirectionalLight('#fff0dc', 2.0); key.position.copy(P(-3.4, -5, 6)); key.target.position.copy(P(0, 0, 1)); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 6; key.shadow.bias = -.0006; key.shadow.normalBias = .02;
Object.assign(key.shadow.camera, { left: -7, right: 7, top: 6, bottom: -4, near: 1, far: 18 }); sc.add(key, key.target);
const fill = new THREE.DirectionalLight('#d8d4ff', .5); fill.position.copy(P(5, -4, 3)); sc.add(fill);
const rim = new THREE.DirectionalLight('#e8dcff', .9); rim.position.copy(P(3, 2.3, 4.5)); sc.add(rim); sc.add(new THREE.HemisphereLight('#efe6ff', '#c9a27c', .55));
const cam = new THREE.PerspectiveCamera(30, 1080 / 1920, .1, 60);

const muat = u => new GLTFLoader().loadAsync('/model/' + u + '.glb').then(g => g.scene);
const tex = u => new THREE.TextureLoader().loadAsync('/model/' + u).then(t => (t.colorSpace = THREE.SRGBColorSpace, t.anisotropy = 8, t));
const logoTex = await tex('logo_b.png'); logoTex.flipY = false;
const meta = await fetch('/model/meta.json').then(r => r.json());

// warna bergaris/zona yang di Blender berupa shader
function pola(m, kode) { m.onBeforeCompile = s => { s.vertexShader = 'varying vec3 vO;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvO=position;'); s.fragmentShader = 'varying vec3 vO;\n' + s.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n' + kode); }; m.customProgramCacheKey = () => kode; return m; }
const gl = h => { const c = new THREE.Color(h); return `vec3(${c.r.toFixed(4)},${c.g.toFixed(4)},${c.b.toFixed(4)})`; };
const POLA = {
  x_topi_bolo: `{float a=atan(vO.x,vO.y-.02)+3.14159;float f=abs(fract(a*26./6.28318)-.5);diffuseColor.rgb=mix(${gl('#7637DC')},${gl('#8CBF4E')},clamp((.16-f)*40.,0.,1.));}`,
  x_cek_topi: `{float f=fract(atan(vO.x,vO.y)*46./6.28318);diffuseColor.rgb=f>.5?${gl('#8CBF4E')}:${gl('#7637DC')};}`,
  x_sepatu_bolo: `{diffuseColor.rgb=mix(diffuseColor.rgb,${gl('#F6F4F6')},clamp((dot(vO,vec3(0.,-.85,-.5))-.13)*150.,0.,1.));diffuseColor.rgb=mix(diffuseColor.rgb,${gl('#A2E032')},clamp((dot(vO,vec3(0.,.3,1.))-.41)*150.,0.,1.));}`,
};
function siapkan(g) { g.traverse(m => { if (!m.isMesh) return; m.castShadow = m.receiveShadow = true; const mt = m.material; if (POLA[mt.name]) pola(mt, POLA[mt.name]);
  if (/logo_?b?$/.test(mt.name) || mt.name.includes('logo')) { m.material = new THREE.MeshStandardMaterial({ map: logoTex, transparent: true, roughness: .5, polygonOffset: true, polygonOffsetFactor: -2 }); m.castShadow = false; } }); }

// ---------- karakter
const VIS = { a: 'A', e: 'E', i: 'E', o: 'o', u: 'U' };
const EMO = { // ekspresi wajah dan kumpulan pose saat bicara
  ketawa: ['ketawa', ['belly', 'explain', 'out', 'thumb']], kaget: ['kaget', ['cheek', 'shrug', 'out']], mikir: ['mikir', ['chin', 'idea', 'explain']], senang: ['ceria', ['explain', 'present', 'relax', 'thumb']],
  sedih: ['sedih', ['relax', 'explain']], jahil: ['sinis', ['explain', 'shrug', 'idea', 'hip']], semangat: ['ceria', ['fistup', 'idea', 'explain', 'out']], girang: ['girang', ['cheer', 'peace']],
  bingung: ['bingung', ['shrug', 'chin', 'out']], takjub: ['takjub', ['cheek', 'out', 'present']], nangis: ['nangis', ['head', 'cheek', 'relax']], malu: ['malu', ['cheek', 'relax', 'peace']], bosan: ['bosan', ['relax', 'hip', 'shrug']],
  ngantuk: ['ngantuk', ['relax', 'chin']], marah: ['kesal', ['hip', 'fistup', 'explain']], panik: ['panik', ['head', 'cheek', 'out']], datar: ['datar', ['relax', 'hip']], lapar: ['takjub', ['belly', 'fistup', 'cheek']] };
const WAJAH = n => (EMO[n] || EMO.senang)[0];
class Tokoh {
  constructor(nama, scene, atlas, M) {
    this.n = nama; this.M = M; this.g = scene; this.o = {}; this.s = []; this.t = rnd(0, 9); siapkan(scene); setEnv(scene, .45);
    scene.traverse(o => { this.o[o.name] = o; if (o.isObject3D) o.rotation.order = 'ZYX'; });   // = urutan XYZ Blender
    scene.traverse(o => { if (o.quaternion && !o.isMesh) o.rotation.setFromQuaternion(o.quaternion, 'ZYX'); });
    const a = k => this.o[`${nama}_${k}`]; this.torso = a('torso'); this.nod = a('nod'); this.head = a('head'); this.ant = a('antenna'); this.pelvis = a('pelvis'); this.breath = a('breath'); this.root = a('root');
    for (const k of ['torso', 'nod', 'head', 'antenna']) this.pegas(a(k), 'rotation', 9, .8);
    for (const S of 'RL') for (const k of ['arm', 'elbow', 'hand']) this.pegas(a(k + S), 'rotation', 11, .72);
    this.pegas(this.pelvis, 'position', 12, .7); this.pegas(this.pelvis, 'scale', 16, .5); this.pegas(this.root, 'rotation', 7, .85);
    this.grip = { R: {}, L: {} }; for (const k in this.o) { const m = k.match(/_hand_([a-z]+)([RL])$/); if (m) { this.grip[m[2]][m[1]] = this.o[k]; this.o[k].visible = m[1] == 'relax'; } }
    this.alis = {}; for (const S of 'RL') { const e = a('brow' + S); this.alis[S] = e; this.pegas(e, 'position', 22, .8); this.pegas(e, 'rotation', 22, .8); }
    scene.updateMatrixWorld(true); this.kulit(scene); this.wajah(atlas); this.expr('ceria'); this.pose('both', 'down', true); this.kedip = rnd(1, 3); this.gest = 0; this.mulut = null;
  }
  pegas(o, p, w, z) { const v = o[p]; this.s.push({ o, p, w, z, x: [v.x, v.y, v.z], v: [0, 0, 0], to: [v.x, v.y, v.z] }); }
  ke(o, p, v, langsung) { const s = this.s.find(q => q.o === o && q.p === p); s.to = v.slice(); if (langsung) { s.x = v.slice(); s.v = [0, 0, 0]; } }
  kulit(scene) { // lengan, kaki, rambut: campur dua tulang sesuai bobot _w dari Blender
    const L = []; scene.traverse(m => { if (m.isMesh && m.userData.hook) L.push(m); });
    for (const m of L) { const h = this.o[m.userData.hook.replace(/[.]/g, '')], g = m.geometry, w = g.attributes._w; if (!h || !w) { console.warn('kulit?', m.name, m.userData.hook); continue; }
      const n = w.count, si = new Uint16Array(n * 4), sw = new Float32Array(n * 4); for (let i = 0; i < n; i++) { const v = Math.min(1, Math.max(0, w.getX(i))); si[i * 4 + 1] = 1; sw[i * 4] = 1 - v; sw[i * 4 + 1] = v; }
      g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4));
      const s = new THREE.SkinnedMesh(g, m.material), tul = new THREE.Object3D(); s.name = m.name; s.castShadow = s.receiveShadow = true; s.frustumCulled = false; m.parent.add(s); s.position.copy(m.position); s.quaternion.copy(m.quaternion); s.scale.copy(m.scale); m.parent.add(tul); m.removeFromParent(); scene.updateMatrixWorld(true);
      s.bind(new THREE.Skeleton([tul, h]), s.matrixWorld); }
  }
  wajah(A) { const M = this.M, at = M.atlas.layers, u = this.u = {}; for (const l of ['extra', 'eyes', 'mouth']) { u['t' + l] = { value: A[l] }; u['s' + l] = { value: new THREE.Vector2(...at[l].scale) }; u['c' + l] = { value: new THREE.Vector2() }; }
    const m = this.o[this.n + '_kepala'].material; m.onBeforeCompile = s => { Object.assign(s.uniforms, u);
      s.vertexShader = 'varying vec3 vO;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvO=position;');
      s.fragmentShader = 'varying vec3 vO;float gMata;\n' + ['extra', 'eyes', 'mouth'].map(l => `uniform sampler2D t${l};uniform vec2 s${l},c${l};`).join('') + '\n' + s.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
      {vec2 q=vec2(vO.x/${M.W.toFixed(3)}+.5,(vO.z-${M.fz.toFixed(3)})/${M.W.toFixed(3)}+.5);float ok=vO.y<-.05&&q.x>.004&&q.x<.996&&q.y>.004&&q.y<.996?1.:0.;vec4 k;gMata=0.;
      ${['extra', 'eyes', 'mouth'].map(l => `k=textureGrad(t${l},q*s${l}+c${l},dFdx(q*s${l}),dFdy(q*s${l}));diffuseColor.rgb=mix(diffuseColor.rgb,k.rgb,k.a*ok);${l == 'eyes' ? 'gMata=k.a*ok;' : ''}`).join('')}}`); }; m.needsUpdate = true; }
  sel(l, n) { const c = this.M.atlas.layers[l].cells[n]; if (c) this.u['c' + l].value.set(...c); }
  mata(n) { this.mt = n; this.sel('eyes', n); let [dz, rt] = meta.BROW[n] || [0, 0]; for (const S of 'RL') { const i = S == 'R' ? 0 : 1, b = this.M.brow[S], z = Array.isArray(dz) ? dz[i] : dz, r = Array.isArray(rt) ? rt[i] : rt, sx = S == 'R' ? -1 : 1; this.ke(this.alis[S], 'position', [b.home[0], b.home[1], b.home[2] + z]); this.ke(this.alis[S], 'rotation', [0, sx * (b.tilt + r * this.M.BR), b.yaw]); } }
  expr(n) { const e = meta.EXPR[n] || meta.EXPR.normal; this.mataDasar = e[0]; this.mulutDasar = e[1]; this.mata(e[0]); this.sel('mouth', e[1]); this.sel('extra', e[2]); }
  pose(S, n, langsung) { if (S == 'both') { this.pose('R', n, langsung); return this.pose('L', n, langsung); } const p = this.M.poses[n]; if (!p) return; const sx = S == 'R' ? -1 : 1, mir = v => [v[0], v[1] * sx, v[2] * sx];
    ['arm', 'elbow', 'hand'].forEach((k, i) => this.ke(this.o[`${this.n}_${k}${S}`], 'rotation', mir(p[i]), langsung)); const f = () => { for (const g in this.grip[S]) this.grip[S][g].visible = g == p[3]; }; langsung ? f() : setTimeout(f, 110); }
  lihat(yaw, pitch = 0, tilt = 0) { this.ke(this.nod, 'rotation', [pitch, tilt, yaw]); }
  lompat(h = .16) { this.ke(this.pelvis, 'scale', [1.08, 1.08, .88]); setTimeout(() => { this.ke(this.pelvis, 'scale', [.95, .95, 1.08]); this.ke(this.pelvis, 'position', [0, 0, .62 + h]); }, 90); setTimeout(() => { this.ke(this.pelvis, 'position', [0, 0, .62]); this.ke(this.pelvis, 'scale', [1, 1, 1]); }, 270); }
  bicara(emo) { this.emo = EMO[emo] || EMO.senang; this.expr(this.emo[0]); this.gest = 0; const m = this.mulut; if (m) this.sel('mouth', m); }
  diam() { this.mulut = null; this.sel('mouth', this.mulutDasar); this.pose('both', 'down'); this.emo = null; }
  ucap(bentuk, e) { if (bentuk !== this.mulut) { const t = performance.now(); if (t - (this.tm || 0) < 60) return; this.tm = t; this.mulut = bentuk; this.sel('mouth', bentuk); } this.kuat = e; }
  maju(dt) {
    this.t += dt; const T = this.t;
    if ((this.kedip -= dt) < 0 && !meta.NO_BLINK.includes(this.mataDasar)) { if (this.mt != 'blink') { this.mata('blink'); this.kedip = .1; } else { this.mata(this.mataDasar); this.kedip = Math.random() < .18 ? .12 : rnd(2.2, 4.4); } }
    if (this.emo && (this.gest -= dt) < 0) { this.gest = rnd(1.3, 2.1); const p = pick(this.emo[1]), S = ['cheer', 'cheek', 'fistup', 'shrug', 'out'].includes(p) && Math.random() < .5 ? 'both' : pick('RL'); if (S != 'both') this.pose(S == 'R' ? 'L' : 'R', 'down'); this.pose(S, p); this.ke(this.head, 'rotation', [rnd(-.03, .07), rnd(-.05, .05), rnd(-.06, .06)]); this.ke(this.torso, 'rotation', [rnd(-.02, .04), rnd(-.03, .03), rnd(-.06, .06)]); }
    for (let k = 0; k < 2; k++) for (const s of this.s) for (let i = 0; i < 3; i++) { const h = dt / 2; s.v[i] += ((s.to[i] - s.x[i]) * s.w * s.w - 2 * s.z * s.w * s.v[i]) * h; s.x[i] += s.v[i] * h; }
    for (const s of this.s) s.o[s.p].set(s.x[0], s.x[1], s.x[2]);
    const a = Math.sin(T * 1.9) * .5 + .5; this.breath.scale.set(1 + .01 * a, 1 + .008 * a, 1 + .015 * a); this.head.rotation.x += .02 * Math.sin(T * 1.3) + (this.kuat || 0) * .07; this.head.rotation.z += .03 * Math.sin(T * .8 + 1); this.head.rotation.y += .02 * Math.sin(T * .63); this.torso.rotation.y += .012 * Math.sin(T * .9);
    if (this.n == 'cewek') { const q = this.s[1].v; this.ke(this.ant, 'rotation', [-q[0] * .05 + .02 * Math.sin(T * 1.1), -q[1] * .05, -q[2] * .07]); }
    if (this.joget) { const f = T * 7; this.pelvis.position.z += .05 * Math.abs(Math.sin(f)); this.torso.rotation.z += .16 * Math.sin(f); this.head.rotation.y += .14 * Math.sin(f + .5); }
    this.kuat = (this.kuat || 0) * .9;
  }
}

// ---------- penonton (tamu) sederhana bergaya sama
function Tamu() {
  const g = new THREE.Group(), mat = c => new THREE.MeshStandardMaterial({ color: c, roughness: .6, envMapIntensity: .45 }), B = (r, sx, sy, sz, m, x, y, z, p = g) => { const o = new THREE.Mesh(new THREE.SphereGeometry(r, 40, 28), m); o.scale.set(sx, sy, sz); o.position.set(x, y, z); o.castShadow = true; p.add(o); return o; };
  const kul = mat('#e0a878'), baju = mat('#7fc7e8'), cel = mat('#3c3a55'), ram = mat('#2b1c1a'), put = mat('#fbfafa'), hit = mat('#1d0f0c'), sep = mat('#f6f4f6'), kaca = mat('#131114');
  const kaki = mat('#3c3a55'), pita = mat('#ef5f8e');
  for (const x of [-.2, .2]) { const k = new THREE.Mesh(new THREE.CapsuleGeometry(.18, .4, 8, 20), kaki); k.rotation.x = Math.PI / 2; k.position.set(x, 0, .42); k.castShadow = true; g.add(k); B(.2, 1, 1.4, .62, sep, x, -.08, .1); }
  B(.46, 1, .88, 1.12, baju, 0, 0, 1.02); const kep = new THREE.Group(); kep.position.set(0, 0, 1.42); g.add(kep); B(.56, 1, .95, .92, kul, 0, 0, .48, kep);
  const tangan = [-1, 1].map(s => { const t = new THREE.Group(); t.position.set(s * .42, 0, 1.26); g.add(t); const l = new THREE.Mesh(new THREE.CapsuleGeometry(.14, .38, 8, 18), baju); l.rotation.x = Math.PI / 2; l.position.z = -.24; l.castShadow = true; t.add(l); B(.13, 1, 1, 1, kul, 0, 0, -.56, t); return t; });
  const mata = [-1, 1].map(s => { const e = new THREE.Group(); e.position.set(s * .2, -.49, .54); kep.add(e); B(.12, 1, .45, 1.1, put, 0, 0, 0, e); B(.068, 1, .5, 1, hit, 0, -.034, 0, e); B(.022, 1, .5, 1, put, .025, -.07, .035, e); return e; });
  for (const s of [-1, 1]) B(.085, 1, .25, .7, mat('#f0907c'), s * .34, -.46, .36, kep); const mul = B(.08, 1.35, .4, .75, mat('#7d1a22'), 0, -.525, .28, kep);
  // rambut: 0-3 cewek, 4-7 cowok, 8-9 netral
  const gaya = [], H = f => { const h = new THREE.Group(); f(h); gaya.push(h); kep.add(h); }, atap = (h, m = ram, t = .72) => B(.6, 1, .98, t, m, 0, .07, .72, h);
  const poni = h => { for (const x of [-.3, -.1, .1, .3]) B(.17, 1, .55, .75, ram, x, -.44 + Math.abs(x) * .22, .84, h); };
  const ikat = (h, x, z) => { for (const s of [-1, 1]) B(.12, 1.15, .6, .85, pita, x + s * .12, -.3, z, h); B(.065, 1, 1, 1, pita, x, -.36, z, h); };
  H(h => { atap(h); poni(h); B(.58, 1.08, .6, 1.25, ram, 0, .3, .28, h); for (const s of [-1, 1]) B(.2, .85, 1.1, 2.5, ram, s * .54, .02, .2, h); ikat(h, .36, 1.06); });      // panjang + pita
  H(h => { atap(h); poni(h); for (const s of [-1, 1]) { B(.27, 1, 1, 1.05, ram, s * .5, .1, 1.08, h); B(.1, 1.1, 1.1, .6, pita, s * .42, .04, .95, h); } });                  // cepol dua
  H(h => { atap(h); poni(h); for (const s of [-1, 1]) { B(.1, 1, 1, 1, pita, s * .6, .05, .5, h); B(.2, .9, .9, 1.9, ram, s * .72, .05, .14, h); B(.13, .9, .9, 1.4, ram, s * .74, .05, -.16, h); } }); // kuncir dua
  H(h => { atap(h); poni(h); for (const s of [-1, 1]) B(.26, .8, 1.2, 1.5, ram, s * .5, .06, .34, h); B(.56, 1.05, .6, .95, ram, 0, .25, .42, h); const bd = new THREE.Mesh(new THREE.TorusGeometry(.585, .045, 10, 50, Math.PI), pita); bd.rotation.x = Math.PI / 2; bd.scale.y = .8; bd.position.set(0, -.04, .68); h.add(bd); }); // bob + bando
  H(h => { B(.59, 1, .98, .66, ram, 0, .08, .74, h); for (let i = 0; i < 9; i++) { const c = new THREE.Mesh(new THREE.ConeGeometry(.13, .36, 14), ram); c.position.set(-.4 + i * .1, -.26 - .1 * Math.sin(i / 8 * 3.14), 1.02 + .1 * Math.sin(i / 8 * 3.14)); c.rotation.set(Math.PI / 2 + .5, 0, (4 - i) * -.12); c.castShadow = true; h.add(c); } }); // jabrik
  H(h => { for (let i = 0; i < 14; i++) B(.19, 1, 1, 1, ram, .46 * Math.cos(i * 2.4), .1 + .38 * Math.sin(i * 2.4), .86 + .1 * Math.sin(i * 5), h); B(.5, 1, 1, .6, ram, 0, .08, .84, h); });  // keriting pendek
  H(h => { const tp = new THREE.Mesh(new THREE.SphereGeometry(.6, 40, 20, 0, 6.3, 0, 1.5), pita); tp.rotation.x = Math.PI / 2; tp.position.set(0, .03, .62); tp.castShadow = true; h.add(tp); B(.36, 1, 1.1, .14, pita, 0, -.5, .7, h); B(.57, 1, .95, .4, ram, 0, .1, .58, h); }); // topi
  H(h => { B(.59, 1, .98, .6, ram, 0, .09, .78, h); for (let i = 0; i < 5; i++) B(.2, 1.1, .8, .6, ram, .3 - i * .15, -.36, .98 - i * .03, h); });                                        // belah samping
  H(h => { atap(h, ram, .66); B(.2, 1.3, .7, .6, ram, .1, -.4, .92, h); });
  H(h => { B(.57, 1, .95, .55, ram, 0, .1, .7, h); const tp = new THREE.Mesh(new THREE.SphereGeometry(.61, 40, 20, 0, 6.3, 0, 1.35), pita); tp.rotation.x = Math.PI / 2; tp.position.set(0, .03, .62); tp.castShadow = true; h.add(tp); const g2 = new THREE.Mesh(new THREE.TorusGeometry(.59, .08, 12, 50), pita); g2.position.set(0, .03, .74); h.add(g2); }); // kupluk
  const cw = [], cwo = []; for (const e of mata) for (let i = 0; i < 2; i++) { const l = B(.028, 2, .7, .7, hit, 0, 0, 0, e), s = e.position.x < 0 ? -1 : 1; l.position.set(s * (.1 + i * .015), -.03, .1 - i * .06); l.rotation.y = s * -.6; cw.push(l); }
  for (const s of [-1, 1]) { const al = B(.12, 1, .35, .26, ram, s * .21, -.49, .73, kep); al.rotation.y = s * -.1; cwo.push(al); B(.04, 1, 1, 1.2, pita, s * .57, -.02, .22, kep); cw.push(kep.children[kep.children.length - 1]); }
  const rok = new THREE.Mesh(new THREE.CylinderGeometry(.4, .62, .5, 40), cel); rok.rotation.x = Math.PI / 2; rok.position.z = .62; rok.castShadow = true; g.add(rok); cw.push(rok);
  const bibir = mul.material;
  const km = new THREE.Group(); for (const s of [-1, 1]) { const t = new THREE.Mesh(new THREE.TorusGeometry(.145, .022, 10, 30), kaca); t.rotation.x = Math.PI / 2; t.position.set(s * .2, -.54, .54); km.add(t); } kep.add(km);
  const warnai = (nama, jk = 'n') => { let h = 7; for (const c of nama) h = (h * 31 + c.charCodeAt(0)) >>> 0; h = Math.imul(h ^ (h >>> 15), 0x45d9f3b) >>> 0; const p = (a, k) => a[(h >>> k) % a.length];
    kul.color.set(p(['#f2c5a0', '#e0a878', '#c98d5c', '#a86c44'], 0)); ram.color.set(p(['#2b1c1a', '#4b3336', '#131114', '#6a3f26'], 9)); pita.color.set(p(['#ef5f8e', '#f2b632', '#8c62e8', '#97cf3a'], 5));
    baju.color.set(p({ c: ['#f58aa8', '#c9a6f5', '#ffd27a', '#9fdcc9', '#f6f4f6'], l: ['#3f7fd6', '#e2683c', '#3fa56b', '#4b4f63', '#f2b632'], n: ['#7fc7e8', '#8c62e8', '#f2b632', '#97cf3a'] }[jk], 3)); cel.color.set(p({ c: ['#e0557f', '#7a5ad0', '#47608c', '#b8557a'], l: ['#3c3a55', '#47608c', '#5a4a42'], n: ['#3c3a55', '#47608c'] }[jk], 6)); kaki.color.set(jk == 'c' ? '#f6f0f4' : cel.color);
    const [d, n] = { c: [0, 4], l: [4, 4], n: [8, 2] }[jk], i0 = d + (h >>> 12) % n; gaya.forEach((x, i) => x.visible = i == i0); cw.forEach(x => x.visible = jk == 'c'); cwo.forEach(x => x.visible = jk == 'l'); km.visible = (h >>> 15) % 4 == 0; bibir.color.set(jk == 'c' ? '#b0283f' : '#7d1a22'); };
  let t = 0, ked = 2, masuk = 0; return { g, warnai, datang() { masuk = 0; }, bicara: false, maju(dt) { t += dt; masuk = Math.min(1, masuk + dt * 2.2); const b = 1 + 2.2 * Math.pow(masuk - 1, 3) + 1.2 * Math.pow(masuk - 1, 2); g.scale.setScalar(Math.max(.001, b)); kep.rotation.set(.03 * Math.sin(t * 1.4), .04 * Math.sin(t * .9), .08 * Math.sin(t * .7)); ked -= dt; if (ked < -.1) ked = rnd(2, 4); mata.forEach(e => e.scale.z = ked < 0 ? .1 : 1); const s = this.bicara ? .5 + .5 * Math.abs(Math.sin(t * 13)) * Math.abs(Math.sin(t * 5.1) + .3) : .22; mul.scale.z = .75 * s; tangan.forEach((q, i) => { const z = i ? 1 : -1; q.rotation.y = z * -(.18 + (this.bicara ? .12 * Math.sin(t * 4 + i) : 0)); q.rotation.x = this.bicara ? -.55 - .35 * Math.sin(t * 3.1 + i * 2) : -.06 * Math.sin(t); }); } };
}
function papan(teks, kecil, w, h, bg) { const c = document.createElement('canvas'); c.width = 1024; c.height = 1024 * h / w | 0; const x = c.getContext('2d'); x.fillStyle = bg; x.beginPath(); x.roundRect(8, 8, 1008, c.height - 16, 60); x.fill(); x.lineWidth = 14; x.strokeStyle = '#fff'; x.stroke(); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = '700 200px Oswald'; x.fillText(teks, 512, c.height * .5 + 72); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: .7, envMapIntensity: .4 })); m.rotation.x = Math.PI / 2; m.receiveShadow = true; return m; }

// ---------- muat semuanya
await document.fonts.load('700 40px Oswald');
const [gB, gC, gK, ...A] = await Promise.all([muat('bolo'), muat('cewek'), muat('kamar'), ...['bolo', 'cewek'].flatMap(c => ['extra', 'eyes', 'mouth'].map(l => tex(`${c}_${l}.png`)))]);
const at = i => ({ extra: A[i], eyes: A[i + 1], mouth: A[i + 2] });
siapkan(gK); setEnv(gK, .4); gK.traverse(m => { if (m.isMesh && m.material.emissiveIntensity > 1.2) m.material.emissiveIntensity = 1.2; if (m.isMesh && m.name == 'tembok') m.castShadow = false; }); W.add(gK);
const bolo = new Tokoh('bolo', gB, at(0), meta.bolo), cewek = new Tokoh('cewek', gC, at(3), meta.cewek), T = { bolo, cewek };
W.add(gB, gC); gB.position.set(.92, -.1, 0); gC.position.set(-.92, -.1, 0); bolo.ke(bolo.root, 'rotation', [0, 0, -.12], 1); cewek.ke(cewek.root, 'rotation', [0, 0, .12], 1);
const tamu = Tamu(); tamu.g.position.set(5.2, .2, 0); W.add(tamu.g); tamu.g.visible = false;
const kar = new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.15, .04, 60), new THREE.MeshStandardMaterial({ color: '#97cf3a', roughness: .9, envMapIntensity: .4 })); kar.rotation.x = Math.PI / 2; kar.position.set(5.2, .2, .02); kar.receiveShadow = true; W.add(kar);
// plakat nama di meja
for (const [t, x, w] of [['BOLO', .95, .62], ['ASISTEN', -.95, .62]]) { const p = papan(t, '', w, .24, x > 0 ? '#3d2ad8' : '#c2477a'); p.position.set(x, -1.6, 1.02); W.add(p); }
// hujan kertas / konfeti
const NK = 160, kf = new THREE.InstancedMesh(new THREE.PlaneGeometry(.09, .12), new THREE.MeshStandardMaterial({ side: 2, roughness: .8 }), NK), kd = []; kf.frustumCulled = false; kf.visible = false; W.add(kf);
for (let i = 0; i < NK; i++) { kd.push({}); kf.setColorAt(i, new THREE.Color(pick(['#ffffff', '#97cf3a', '#8c62e8', '#f2b632', '#ef7f8e']))); }
function hujan(d) { kf.visible = true; kf.userData.s = d; for (const k of kd) Object.assign(k, { x: rnd(-2.6, 2.6), y: rnd(-2.4, .6), z: rnd(3.5, 8), v: rnd(1.2, 2.2), r: rnd(0, 6), w: rnd(2, 6) }); }

// ---------- kamera: [titik lihat, tinggi bingkai (m), sudut kiri-kanan, naik]
const SHOT = { duo: [[0, -.1, 1.9], 6.2, 0, .07], bolo: [[.92, -.1, 2.02], 3.7, .1, .03], bolo2: [[.92, -.1, 2.1], 3.3, .26, .0], cewek: [[-.92, -.1, 2.02], 3.7, -.1, .03], cewek2: [[-.92, -.1, 2.1], 3.3, .14, 0], tamu: [[5.2, .2, 1.85], 4.2, .1, .04] };
let sh = 'duo', tSh = 0; const kam = { p: new THREE.Vector3(), l: new THREE.Vector3() };
function shot(n) { if (n != sh) { sh = n; tSh = 0; } }
function kamera(dt) { tSh += dt; const [c, h, y, e] = SHOT[sh], d = h / 2 / Math.tan(cam.fov * Math.PI / 360) * (1.03 - .05 * Math.min(1, tSh / 7)), w = performance.now() / 1000; kam.l.copy(P(...c)); kam.p.copy(P(c[0] + Math.sin(y) * d + .02 * Math.sin(w * .5), c[1] - Math.cos(y) * Math.cos(e) * d, c[2] + Math.sin(e) * d + .015 * Math.sin(w * .7))); cam.position.copy(kam.p); if (guncang > 0) { cam.position.x += rnd(-1, 1) * guncang * .4; cam.position.y += rnd(-1, 1) * guncang * .4; } cam.lookAt(kam.l); }

// ---------- suara + mulut
let ac, an, buf, main = null, lewati = false, gerbang = 0;
function nyala() { ac = new AudioContext(); an = ac.createAnalyser(); an.fftSize = 1024; buf = new Float32Array(1024); an.connect(ac.destination); }
function bunyi(f0, f1, d, v = .12, tipe = 'sine') { if (!ac) return; const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime; o.type = tipe; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + d); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(g).connect(ac.destination); o.start(); o.stop(t + d); }
const DIAM = Object.fromEntries(['bicara', 'lihat', 'lompat', 'diam', 'ucap', 'expr', 'sel'].map(n => [n, () => { }]));   // penanya: mulutnya digerakkan lewat tamu.bicara
async function ucapkan(b, opsi = {}) {
  const [em1, em2] = (b.emosi || 'senang').split('>'); let ganti = !em2; const k = T[b.who] || DIAM, lain = b.who == 'bolo' ? cewek : bolo; shot(opsi.shot || b.who + pick(['', '2'])); const arah = b.who == 'bolo' ? -.32 : .32; lain.lihat(-arah, 0); lain.expr(em1 == 'sedih' ? 'sedih' : opsi.reaksi ? WAJAH(opsi.reaksi) : pick(['normal', 'ceria'])); k.bicara(em1); k.lihat(opsi.shot == 'tamu' ? 0 : pick([0, 0, arah * .5]), 0, rnd(-.05, .05)); if (['kaget', 'girang', 'semangat', 'panik'].includes(em1)) k.lompat(.1);
  $('#siapa').textContent = opsi.nama ? opsi.nama.toUpperCase() : b.who == 'bolo' ? 'BOLO' : 'ASISTEN'; $('#siapa').className = 'on ' + (b.who == 'bolo' || b.who == 'tamu_l' ? 'bolo' : 'cewek'); let src = null, dur = Math.max(1.8, b.teks.length * .065);
  const kata = b.teks.split(/\s+/); if (b.url) try { const a = await ac.decodeAudioData(await (await fetch(b.url)).arrayBuffer()); src = ac.createBufferSource(); src.buffer = a; src.connect(an); dur = a.duration; } catch (e) { console.warn('suara', e); }
  const kt = b.kata && b.kata.length ? b.kata : kata.map((w, i) => ({ w, t: dur * i / kata.length, d: dur / kata.length }));
  // potong subtitle 2-4 kata
  const pot = []; let c = []; kt.forEach((w, i) => { const g = i ? w.t - kt[i - 1].t - kt[i - 1].d : 0; if (c.length && (c.length == 3 || c.reduce((s, j) => s + kt[j].w.length, 0) + w.w.length > 16 || g > .3)) { pot.push(c); c = []; } c.push(i); }); if (c.length) pot.push(c);
  const t0 = ac.currentTime + .03; if (src) src.start(t0); let last = -1;
  await new Promise(ok => { main = { k, stop() { try { src && src.stop(); } catch (e) { } ok(); }, maju() { const t = ac.currentTime - t0; if (!ganti && t > dur * .5) { ganti = true; k.bicara(em2); if (['kaget', 'girang', 'panik', 'semangat'].includes(em2)) k.lompat(.1); lain.expr(em2 == 'sedih' || em2 == 'nangis' ? 'sedih' : 'ceria'); } if (t > dur + .12 || lewati) { this.stop(); return; } let e = 0; if (src) { an.getFloatTimeDomainData(buf); let s = 0; for (const v of buf) s += v * v; e = Math.min(1, Math.sqrt(s / buf.length) * 7); }
      else e = .4 + .4 * Math.abs(Math.sin(t * 14)); let i = -1; for (let j = 0; j < kt.length; j++) if (kt[j].t - .04 <= t) i = j; let b_ = 'M'; if (e > .07 && i >= 0) { const w = kt[i].w.toLowerCase(), vs = w.match(/[aeiou]/g) || ['e'], f = Math.min(.999, Math.max(0, (t - kt[i].t) / Math.max(kt[i].d, .05))); b_ = VIS[vs[f * vs.length | 0]]; if ('mbp'.includes(w[0]) && f < .14) b_ = 'M'; if (e < .25 && b_ == 'A') b_ = 'E'; } k.ucap(b_, e);
      if (opsi.shot == 'tamu') tamu.bicara = e > .07; if (i != last && i >= 0) { last = i; const p = pot.find(q => q.includes(i)); const s = $('#sub'); s.textContent = ''; p.forEach((j, n) => { const el = document.createElement(j == i ? 'em' : 'span'); el.textContent = (n ? ' ' : '') + kt[j].w.toUpperCase(); s.append(el); }); } } }; });
  main = null; k.diam(); tamu.bicara = false; $('#sub').textContent = ''; $('#siapa').className = ''; lain.expr(em1 == 'sedih' ? 'sedih' : 'ceria');
}

// ---------- alur siaran
const giftAntre = []; let sepi = 0;
const post = (u, d) => fetch(u, { method: 'POST', body: JSON.stringify(d || {}) }).then(r => r.json());
function kom(nama, teks) { const k = $('#kom'); k.className = teks ? 'on' : ''; if (teks) { k.children[0].textContent = nama; k.children[1].textContent = teks; } }
let DG = null, iDG = 0;
function putarGift() { const w = $('#gift'); w.textContent = ''; for (let n = 0; n < 2; n++) { const g = DG[iDG++ % DG.length], e = document.createElement('div'); e.textContent = `${g.emoji} ${g.nama}: ${g.ket}`; w.append(e); } }
function tambahGift(d) { const s = giftAntre.find(x => x.nama == d.nama && x.efek == d.efek && x.hadiah == d.hadiah); if (s) { s.banyak += d.banyak; s.total += d.total; return; } giftAntre.push(d); giftAntre.sort((a, b) => b.total - a.total); }
// emoji terbang
const eTex = {}, zarah = []; let gelap = 0, gelapKe = 0, guncang = 0;
function emo(e) { if (eTex[e]) return eTex[e]; const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'); x.font = '190px "Segoe UI Emoji"'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(e, 128, 140); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return eTex[e] = t; }
function zar(e, o) { if (zarah.length > 260) return; const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: e ? emo(e) : emo('⭐'), transparent: true, depthWrite: false, toneMapped: false })); s.material.rotation = o.rot || 0; W.add(s); zarah.push(Object.assign({ s, t: 0, x: 0, y: -1.6, z: 2, vx: 0, vz: 0, g: 0, spin: 0, u: .4, umur: 4 }, o)); }
const ZAR = {
  hujan: (e, n = 60, u = .34) => { for (let i = 0; i < n; i++) zar(e, { x: rnd(-1.9, 1.9), y: rnd(-2.2, .6), z: rnd(4.4, 9), vz: -rnd(1.5, 2.5), spin: rnd(-2, 2), u: u * rnd(.8, 1.3), umur: 5.5 }); },
  naik: (e, n = 36, u = .36) => { for (let i = 0; i < n; i++) zar(e, { x: rnd(-1.7, 1.7), y: rnd(-2.2, -1), z: rnd(-3, .4), vz: rnd(1.2, 2.2), goyang: rnd(.1, .4), u: u * rnd(.7, 1.3), umur: 5 }); },
  semprot: (e, n = 60, u = .34) => { for (let i = 0; i < n; i++) { const k = i % 2 ? 1 : -1; zar(e, { x: k * 2, z: rnd(.6, 1.2), y: -1.9, vx: -k * rnd(.5, 2.6), vz: rnd(4, 7), g: 6, spin: rnd(-4, 4), u: u * rnd(.8, 1.2), umur: 3.2, tunda: i * .035 }); } },
  besar: (e, u = 1.5) => zar(e, { x: 0, y: -2, z: 1.75, u, umur: 3.6, pop: 1 }),
  lewat: (e, u = 2, z = 2.3, lama = 4.5, ke = 1) => zar(e, { x: -ke * (1.6 + u), y: -2.2, z, vx: ke * (3.2 + 2 * u) / lama, u, umur: lama, ayun: .25, balik: ke > 0 }),
  dekat: (e, x, n = 22) => { for (let i = 0; i < n; i++) zar(e, { x: x + rnd(-1.3, 1.3), y: rnd(.35, .75), z: rnd(-.4, 1.4), vz: rnd(.7, 1.4), goyang: rnd(.05, .2), u: rnd(.22, .4), umur: 5, tunda: i * .09 }); },
  kembang: (n = 6) => { for (let k = 0; k < n; k++) { const cx = rnd(-1.4, 1.4), cz = rnd(2.4, 4.1), e = pick(['⭐', '✨', '💜', '💚', '🟡']); for (let i = 0; i < 18; i++) { const a = i / 18 * 6.283, v = rnd(1.1, 1.7); zar(e, { x: cx, y: -.9, z: cz, vx: Math.cos(a) * v, vz: Math.sin(a) * v, g: .7, u: .2, umur: 1.5, tunda: k * .55, pudar: 1, letus: i == 0 }); } } } };
function majuZarah(dt) { for (let i = zarah.length - 1; i >= 0; i--) { const p = zarah[i]; if (p.tunda > 0) { p.tunda -= dt; p.s.visible = false; if (p.tunda <= 0 && p.letus) bunyi(180, 50, .3, .12, 'triangle'); continue; } p.s.visible = true; p.t += dt; p.vz -= p.g * dt; p.x += p.vx * dt; p.z += p.vz * dt; p.s.material.rotation += p.spin * dt; let u = p.u; if (p.pop) u *= p.t < .5 ? 1 - Math.exp(-9 * p.t) * Math.cos(16 * p.t) : p.umur - p.t < .3 ? Math.max(0, (p.umur - p.t) / .3) : 1 + .04 * Math.sin(p.t * 6);
  p.s.position.set(p.x + (p.goyang ? p.goyang * Math.sin(p.t * 3 + p.z) : 0), p.y, p.z + (p.ayun ? p.ayun * Math.sin(p.t * 3) : 0)); p.s.scale.set(u, u, 1); p.s.material.opacity = Math.min(1, (p.umur - p.t) / (p.pudar ? p.umur : .5)); if (p.t > p.umur) { W.remove(p.s); p.s.material.dispose(); zarah.splice(i, 1); } }
  gelap += (gelapKe - gelap) * Math.min(1, dt * 3); R.toneMappingExposure = .8 * (1 - .68 * gelap); guncang = Math.max(0, guncang - dt * .12); }
const nada = (a, d = .12, v = .1, t = 'triangle') => a.forEach((f, i) => setTimeout(() => bunyi(f, f * .98, d * 1.8, v, t), i * d * 1000)), RIANG = [523, 659, 784, 1047], POP = [660, 990];
function auman() { bunyi(150, 45, 1.3, .22, 'sawtooth'); bunyi(95, 38, 1.4, .2, 'square'); guncang = .16; }
// reaksi tiap gift: lama = detik minimal; B/C = [ekspresi, pose] Bolo/cewek
const FX = {
  mawar: { B: ['malu', 'cheek'], C: ['ceria', 'peace'], ke: () => { ZAR.naik('🌹', 22); ZAR.besar('🌹', 1); nada(POP); } },
  kopi: { B: ['kaget', 'fistup'], C: ['ketawa', 'belly'], ke: () => { ZAR.besar('☕', 1.2); nada([300, 500, 900]); guncang = .05; } },
  tiktok: { B: ['girang', 'cheer'], C: ['girang', 'fistup'], joget: 2.4, ke: () => { ZAR.naik('🎵', 30); nada(RIANG); } },
  eskrim: { B: ['kaget', 'cheek'], C: ['ketawa', 'cheek'], ke: () => { ZAR.besar('🍦', 1.3); ZAR.hujan('❄️', 30, .24); nada([1400, 1200, 1000], .1); } },
  jarihati: { B: ['malu', 'peace'], C: ['kedip', 'peace'], ke: () => { ZAR.naik('💜', 30); ZAR.naik('💚', 18); nada(RIANG); } },
  padang: { B: ['girang', 'cheer'], C: ['takjub', 'fistup'], ke: () => { ZAR.besar('🍛', 1.6); ZAR.hujan('🌶️', 24, .3); nada(RIANG); } },
  sate: { B: ['ketawa', 'fistup'], C: ['takjub', 'cheek'], ke: () => { ZAR.semprot('🍢', 44, .5); nada(RIANG); } },
  rosa: { B: ['ceria', 'present'], C: ['girang', 'cheek'], ke: () => { ZAR.hujan('🌺', 46); ZAR.hujan('🌸', 30); nada(RIANG); } },
  donat: { B: ['takjub', 'cheer'], C: ['ketawa', 'belly'], ke: () => { ZAR.hujan('🍩', 60, .42); nada(POP); } },
  origami: { B: ['takjub', 'cheek'], C: ['takjub', 'cheek'], ke: () => { for (let i = 0; i < 8; i++) zar('🕊️', { x: -2.4 - i * .5, y: -1.9, z: 2.1 + rnd(0, 1.6), vx: 1.4, vz: .15, ayun: .18, u: .55, umur: 6 }); nada([784, 880, 988, 1175], .18); } },
  konfeti: { B: ['girang', 'cheer'], C: ['girang', 'cheer'], joget: 2.6, ke: () => { hujan(7); ZAR.semprot('🎉', 24, .4); ZAR.hujan('🎓', 26, .42); nada([...RIANG, 1319]); } },
  corgi: { B: ['takjub', 'cheek'], C: ['girang', 'cheek'], ke: () => { ZAR.lewat('🐕', 1.5, 1.55, 5); ZAR.naik('🐾', 22, .3); nada([600, 900, 600, 900], .1, .1, 'square'); } },
  balon: { B: ['girang', 'cheer'], C: ['girang', 'cheer'], joget: 4.5, ke: () => { ZAR.naik('🎈', 44, .55); nada(RIANG); } },
  uang: { B: ['girang', 'cheer'], C: ['takjub', 'cheer'], joget: 1.8, ke: () => { ZAR.semprot('💸', 60, .42); ZAR.hujan('💵', 60, .42); nada([...RIANG, 1319, 1568]); } },
  angsa: { B: ['takjub', 'cheek'], C: ['takjub', 'cheek'], ke: () => { ZAR.lewat('🦢', 1.8, 2.8, 5.5, -1); ZAR.naik('🤍', 20, .28); nada([523, 659, 784, 659], .2); } },
  galaksi: { B: ['takjub', 'cheer'], C: ['takjub', 'cheek'], gelap: .85, ke: () => { ZAR.naik('✨', 60, .34); ZAR.lewat('🪐', 1.3, 3.1, 6); ZAR.hujan('⭐', 40, .22); nada([392, 523, 659, 784, 988], .22, .1, 'sine'); } },
  kembangapi: { B: ['girang', 'cheer'], C: ['takjub', 'cheer'], gelap: .75, joget: 2, ke: () => { ZAR.kembang(9); } },
  paus: { B: ['panik', 'head'], C: ['takjub', 'cheer'], gelap: .3, ke: () => { ZAR.lewat('🐳', 2.8, 2.4, 7); ZAR.naik('🫧', 50, .3); guncang = .07; bunyi(120, 320, 1.4, .18); } },
  singa: { B: ['kaget', 'cheer'], C: ['panik', 'cheek'], gelap: .55, joget: 2.5, lama: 9, ke: () => { auman(); ZAR.besar('🦁', 2.7); setTimeout(() => { ZAR.semprot('👑', 40, .42); ZAR.kembang(8); hujan(7); nada([...RIANG, 1319, 1568]); }, 2600); } },
  semesta: { B: ['nangis', 'cheer'], C: ['nangis', 'cheer'], gelap: .9, joget: 3, lama: 10, ke: () => { ZAR.lewat('🚀', 2.2, 2.5, 4); ZAR.naik('✨', 60, .34); guncang = .1; setTimeout(() => { ZAR.kembang(10); ZAR.hujan('🌟', 50, .36); hujan(7); }, 2500); nada([392, 523, 659, 784, 1047, 1319], .2); } },
  lain1: { B: ['ceria', 'thumb'], C: ['ceria', 'peace'], ke: e => { ZAR.naik(e, 20); nada(POP); } },
  lain10: { B: ['girang', 'fistup'], C: ['girang', 'cheer'], joget: 2.2, ke: e => { ZAR.semprot(e, 40); nada(RIANG); } },
};
async function efekGift(g) {
  const b = $('#ban'), f = FX[g.efek] || FX.lain1, s = document.createElement('small'); b.textContent = g.nama.toUpperCase(); s.textContent = `${g.emoji} ${g.hadiah}` + (g.banyak > 1 ? ` x${g.banyak}` : ''); b.append(s); b.className = 'on'; kom(); tamu.g.visible = false; shot('duo');
  const gaya = () => { bolo.expr(f.B[0]); bolo.pose('both', f.B[1]); cewek.expr(f.C[0]); cewek.pose('both', f.C[1]); }; gaya(); bolo.lompat(); cewek.lompat(); gelapKe = f.gelap || 0; f.ke(g.emoji); const t0 = performance.now(); await tidur(.9);
  const ramai = giftAntre.length > 3 && g.total < 100; if (!ramai) for (const l of g.baris) { if (lewati) break; await ucapkan(l, { shot: 'duo' }); } gaya();
  if (f.joget && !ramai) { if (!f.lama) f.ke(g.emoji); bolo.joget = cewek.joget = true; const n = Math.round(f.joget / .4); for (let i = 0; i < n && !lewati; i++) { bolo.pose('both', i % 2 ? 'cheer' : 'fistup'); cewek.pose('both', i % 2 ? 'fistup' : 'cheer'); bunyi(i % 2 ? 330 : 440, i % 2 ? 320 : 430, .16, .07, 'triangle'); await tidur(.4); } }
  while (performance.now() - t0 < (f.lama || 3) * 1000 && !lewati && !ramai) await tidur(.1);
  b.className = ''; gelapKe = 0; bolo.joget = cewek.joget = false; for (const k of [bolo, cewek]) { k.pose('both', 'down'); k.expr('ceria'); k.lihat(0); }
}
async function siaran() { while (true) try {
  lewati = false; while (giftAntre.length) await efekGift(giftAntre.shift());
  const { giliran: g } = await post('/api/berikut', { sepi: sepi > 9 }); if (!g) { shot('duo'); await tidur(.7); sepi += .7; if (sepi > 3) for (const k of [bolo, cewek]) if (Math.random() < .15) k.lihat(rnd(-.25, .25), rnd(-.05, .08)); continue; }
  sepi = 0; if (g.id) { tamu.warnai(g.nama, g.jk); tamu.g.visible = true; tamu.datang(); kom(g.nama, g.teks); bunyi(300, 900, .15); if (g.baris[0]) await ucapkan(g.baris[0], { shot: 'tamu', nama: g.nama }); }
  if (g.reaksi && !lewati) { // jeda lucu: dua-duanya bereaksi dulu
    tamu.g.visible = false; shot('duo'); const P = { bingung: 'shrug', panik: 'head', kaget: 'cheek', takjub: 'cheek', girang: 'cheer', malu: 'cheek', lapar: 'belly', mikir: 'chin', ketawa: 'belly', semangat: 'fistup', datar: 'down', bosan: 'hip', sinis: 'hip', sedih: 'relax' };
    [bolo, cewek].forEach((k, i) => { const r = g.reaksi[i]; k.expr(r == 'sinis' ? r : WAJAH(r)); k.pose('both', P[r] || 'cheek'); k.lihat(i ? .18 : -.18, 0, i ? .06 : -.06); k.lompat(.07); }); nada([420, 340], .14, .09); ZAR.besar(g.efek, .8); await tidur(1.1); }
  for (const b of g.baris.slice(g.id ? 1 : 0)) { if (lewati) break; if (g.efek && b.who == 'bolo') { if (!g.sudah) { g.sudah = 1; ZAR.dekat(g.efek, .92); } } await ucapkan(b, g.reaksi && b.who == 'bolo' ? { reaksi: g.reaksi[1] } : {}); await tidur(.15); if (b.who == 'bolo') kom(); }
  kom(); for (const k of [bolo, cewek]) k.lihat(0); tamu.g.visible = false; await tidur(.3);
} catch (e) { console.error(e); $('#sub').textContent = ''; await tidur(1.5); } }
const es = new EventSource('/api/aliran'); es.onmessage = m => { const d = JSON.parse(m.data); if (d.tipe == 'status') { $('#ant').textContent = 'Antre ' + d.antrean; if (UJI && d.tiktok) $('#utt').textContent = 'TikTok: ' + ({ mati: 'mati', menyambung: 'menyambung', menunggu: 'menunggu LIVE', tersambung: 'tersambung', gangguan: 'gangguan' }[d.tiktok.keadaan]); if (!DG) { DG = d.gift; putarGift(); setInterval(putarGift, UJI ? 5000 : 15000); if (UJI) for (const g of DG) $('#ug').append(new Option(`${g.emoji} ${g.nama} (${g.koin})`, g.nama)); } } if (d.tipe == 'gift') tambahGift(d); if (d.tipe == 'atur' && d.aksi != 'lanjut') { lewati = true; kom(); } };

const jam = new THREE.Clock(), M4 = new THREE.Object3D(); let nF = 0, tF = performance.now(); window.ukur = { fps: 0 };
function gambar() { const dt = Math.min(.05, jam.getDelta()); if (main) main.maju(); bolo.maju(dt); cewek.maju(dt); if (tamu.g.visible) tamu.maju(dt);
  if (kf.visible) { kf.userData.s -= dt; kd.forEach((k, i) => { k.z -= k.v * dt; k.r += k.w * dt; if (k.z < 0 && kf.userData.s > 2) k.z = rnd(4, 6); M4.position.set(k.x + .15 * Math.sin(k.r), k.y, k.z); M4.rotation.set(k.r, k.r * .7, 0); M4.updateMatrix(); kf.setMatrixAt(i, M4.matrix); }); kf.instanceMatrix.needsUpdate = true; if (kf.userData.s < 0) kf.visible = false; }
  majuZarah(dt); kamera(dt); R.render(sc, cam); nF++; const t = performance.now(); if (t - tF > 2000) { window.ukur = { fps: Math.round(nF * 1000 / (t - tF)), tri: R.info.render.triangles, shot: sh }; nF = 0; tF = t; } requestAnimationFrame(gambar); }
kamera(0); gambar(); window.LB = { bolo, cewek, tamu, shot, SHOT, efekGift, kom, FX, zarah };
$('#muat').textContent = 'Panggung siap'; const bt = $('#mulai button'); bt.disabled = false; bt.onclick = () => { nyala(); $('#mulai').remove(); siaran(); }; if (location.search.includes('mulai')) { bt.click(); ac.resume(); }
