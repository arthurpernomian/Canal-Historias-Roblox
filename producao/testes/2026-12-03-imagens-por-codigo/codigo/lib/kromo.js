// O Kromo em 3D, feito só de código, a partir da folha de 4 vistas oficial
// (producao/avatar/oficial/folha-4-vistas.png). Unidade: 1 = 100 px da folha;
// o chão fica em y = 0 e ele olha para +z. A esquerda do personagem é +x.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { facetar, mat, malha, apontar, rng } from './comum.js';

export const CORES = {
  pele: '#F2A55D', peleZumbi: '#98BF8C', cabelo: '#1E1A18', moletom: '#A5D22B',
  punho: '#22392A', calca: '#3A3938', tenis: '#E4DBD5', sola: '#A5D22B',
  dente: '#EEE4C9', costura: '#2B5E24', curativo: '#ECB27A', almofada: '#F6D7A8',
  capuzDentro: '#3E6A1A', olho: '#F5F2EA', preto: '#141414', rasgo: '#2C5E25', rasgoFundo: '#C9824A',
};

const caixa = (w, h, d, seg, raio, facetas, semente) =>
  facetar(new RoundedBoxGeometry(w, h, d, seg, raio), facetas, semente);

// ---------- o rosto: um decalque 2D, como nos avatares de blocos ----------
const PLANO = 1.9, K = 1024 / PLANO;
const X = (u) => 512 + u * K, Y = (v) => 512 - v * K;

function oval(x, cx, cy, rx, ry, cor) {
  x.fillStyle = cor; x.beginPath(); x.ellipse(X(cx), Y(cy), rx * K, ry * K, 0, 0, Math.PI * 2); x.fill();
}

function sobrancelha(x, a, ctrl, b, larg) {
  x.strokeStyle = CORES.preto; x.lineWidth = larg * K; x.lineCap = 'round';
  x.beginPath(); x.moveTo(X(a[0]), Y(a[1])); x.quadraticCurveTo(X(ctrl[0]), Y(ctrl[1]), X(b[0]), Y(b[1])); x.stroke();
}

const ROSTOS = {
  feliz(x) { // o sorriso confiante da folha oficial
    for (const s of [-1, 1]) {
      oval(x, s * 0.27, -0.02, 0.07, 0.14, CORES.preto);
      sobrancelha(x, [s * 0.46, 0.33], [s * 0.3, 0.33], [s * 0.13, 0.24], 0.095);
    }
    const cx = 512, cy = Y(-0.39);
    const boca = () => {
      x.beginPath();
      x.moveTo(cx - 172, cy - 30);
      x.quadraticCurveTo(cx, cy + 4, cx + 172, cy - 30);
      x.bezierCurveTo(cx + 146, cy + 98, cx - 146, cy + 98, cx - 172, cy - 30);
      x.closePath();
    };
    boca(); x.fillStyle = '#FFFFFF'; x.fill();
    x.strokeStyle = '#DADADA'; x.lineWidth = 6;
    x.beginPath(); x.moveTo(cx - 124, cy + 24); x.quadraticCurveTo(cx, cy + 56, cx + 124, cy + 24); x.stroke();
    x.strokeStyle = CORES.preto; x.lineWidth = 14; x.lineJoin = 'round'; boca(); x.stroke();
  },
  zumbi(x, pele) { // pálpebras caídas, olheiras e sorriso bobo
    for (const s of [-1, 1]) {
      oval(x, s * 0.27, -0.03, 0.07, 0.135, CORES.preto);
      x.save(); x.beginPath(); x.ellipse(X(s * 0.27), Y(-0.03), 0.08 * K, 0.15 * K, 0, 0, Math.PI * 2); x.clip();
      x.fillStyle = pele; x.fillRect(X(s * 0.27 - 0.1), Y(0.14), 0.2 * K, (0.14 - 0.01) * K); x.restore();
      x.strokeStyle = '#1D2A1B'; x.lineWidth = 0.03 * K; x.lineCap = 'round';
      x.beginPath(); x.moveTo(X(s * 0.27 - 0.085), Y(0.01)); x.lineTo(X(s * 0.27 + 0.085), Y(0.01)); x.stroke();
      x.strokeStyle = 'rgba(60, 92, 52, 0.55)'; x.lineWidth = 0.035 * K;
      x.beginPath(); x.ellipse(X(s * 0.27), Y(-0.18), 0.1 * K, 0.045 * K, 0, 0.15 * Math.PI, 0.85 * Math.PI); x.stroke();
      sobrancelha(x, [s * 0.43, 0.3], [s * 0.3, 0.35], [s * 0.15, 0.33], 0.085);
    }
    const boca = () => {
      x.beginPath();
      x.moveTo(X(-0.27), Y(-0.35));
      x.quadraticCurveTo(X(0.02), Y(-0.39), X(0.31), Y(-0.32));
      x.bezierCurveTo(X(0.28), Y(-0.64), X(-0.22), Y(-0.64), X(-0.27), Y(-0.35));
      x.closePath();
    };
    boca(); x.fillStyle = '#4A2323'; x.fill();
    x.save(); boca(); x.clip();
    oval(x, 0.06, -0.54, 0.14, 0.075, '#E46F7B');
    x.fillStyle = '#FFFFFF'; x.fillRect(X(-0.05), Y(-0.35), 0.1 * K, 0.08 * K);
    x.restore();
    x.strokeStyle = CORES.preto; x.lineWidth = 0.026 * K; x.lineJoin = 'round'; boca(); x.stroke();
  },
};

function texturaRosto(tipo, pele) {
  const c = document.createElement('canvas'); c.width = c.height = 1024;
  ROSTOS[tipo](c.getContext('2d'), pele);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}

// ---------- o capuz de zumbi ----------
// Um ovo de facetas, mais largo embaixo (cai sobre os ombros), com a frente
// cortada por um plano inclinado: a abertura do rosto fica mais baixa, e o
// alto do capuz é a cabeça do zumbi (o olho, o curativo e as costuras).
const CAPUZ = { c: new THREE.Vector3(0, 1.2, -0.1), r: new THREE.Vector3(1.7, 1.48, 1.75), corte: 0.66, inclina: 0.25, alarga: 0.14, desce: 1.15 };
const EIXO = new THREE.Vector3(0, -Math.sin(CAPUZ.inclina), Math.cos(CAPUZ.inclina));
const CIMA = new THREE.Vector3(0, Math.cos(CAPUZ.inclina), Math.sin(CAPUZ.inclina));
const RAIO_ABERTURA = Math.sqrt(1 - CAPUZ.corte ** 2);

function deformar(v) { // da esfera unitária para o capuz
  const { c, r, alarga, desce } = CAPUZ;
  let { x, y, z } = v;
  if (y < 0) { const s = 1 + alarga * -y; x *= s; z *= s; y *= desce; }
  return new THREE.Vector3(c.x + x * r.x, c.y + y * r.y, c.z + z * r.z);
}

function desdeformar(p) { // o caminho de volta, para achar pontos da superfície
  const { c, r, alarga, desce } = CAPUZ;
  let x = (p.x - c.x) / r.x, y = (p.y - c.y) / r.y, z = (p.z - c.z) / r.z;
  if (y < 0) { y /= desce; const s = 1 + alarga * -y; x /= s; z /= s; }
  return new THREE.Vector3(x, y, z);
}

function cascaCapuz() {
  const { corte } = CAPUZ;
  let g = new THREE.IcosahedronGeometry(1, 5);
  g.deleteAttribute('normal'); g.deleteAttribute('uv');
  g = mergeVertices(g, 1e-4);
  const p = g.attributes.position, dentro = [];
  for (let i = 0; i < p.count; i++) {
    const v = new THREE.Vector3(p.getX(i), p.getY(i), p.getZ(i)), d = v.dot(EIXO);
    if (d > corte) { // dentro da abertura: vai para a borda
      dentro[i] = true;
      const q = v.clone().addScaledVector(EIXO, -d);
      if (q.lengthSq() < 1e-9) q.set(1, 0, 0);
      v.copy(EIXO).multiplyScalar(corte).addScaledVector(q.normalize(), RAIO_ABERTURA);
    }
    const w = deformar(v); p.setXYZ(i, w.x, w.y, w.z);
  }
  const idx = g.index.array, novo = [];
  for (let t = 0; t < idx.length; t += 3) {
    if (dentro[idx[t]] && dentro[idx[t + 1]] && dentro[idx[t + 2]]) continue;
    novo.push(idx[t], idx[t + 1], idx[t + 2]);
  }
  g.setIndex(novo);
  return facetar(g, 0.035, 11);
}

// Ponto da superfície do capuz numa direção (a partir do centro), e a normal.
function noCapuz(dx, dy, dz) {
  const { c } = CAPUZ, d = new THREE.Vector3(dx, dy, dz).normalize();
  const f = (p) => desdeformar(p).length() - 1;
  let a = 0, b = 4;
  for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (f(c.clone().addScaledVector(d, m)) < 0) a = m; else b = m; }
  const p = c.clone().addScaledVector(d, (a + b) / 2), e = 1e-3;
  const n = new THREE.Vector3(
    f(p.clone().add(new THREE.Vector3(e, 0, 0))) - f(p.clone().add(new THREE.Vector3(-e, 0, 0))),
    f(p.clone().add(new THREE.Vector3(0, e, 0))) - f(p.clone().add(new THREE.Vector3(0, -e, 0))),
    f(p.clone().add(new THREE.Vector3(0, 0, e))) - f(p.clone().add(new THREE.Vector3(0, 0, -e)))).normalize();
  return { p, n };
}

function naBorda(graus, recuo = 0) { // ponto da borda da abertura, puxado para dentro
  const a = graus * Math.PI / 180, R = RAIO_ABERTURA - recuo;
  return deformar(EIXO.clone().multiplyScalar(CAPUZ.corte)
    .add(new THREE.Vector3(R * Math.cos(a), 0, 0)).addScaledVector(CIMA, R * Math.sin(a)));
}

// Uma ponta de cabelo fura o capuz se sai da casca sem passar pela abertura.
function furaCapuz(ponta) {
  const u = desdeformar(ponta);
  return u.length() > 0.95 && u.dot(EIXO) < CAPUZ.corte;
}

function naNormal(obj, n) { obj.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), n); }

function texturaCurativo() {
  const c = document.createElement('canvas'); c.width = 512; c.height = 160;
  const x = c.getContext('2d');
  x.fillStyle = CORES.curativo; x.beginPath(); x.roundRect(4, 4, 504, 152, 76); x.fill();
  x.fillStyle = 'rgba(150, 90, 40, 0.45)';
  for (const [px, py] of [[70, 55], [110, 105], [150, 55], [362, 55], [402, 105], [442, 55]]) {
    x.beginPath(); x.arc(px, py, 9, 0, Math.PI * 2); x.fill();
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

function capuz(g) {
  const casca = cascaCapuz();
  g.add(malha(casca, mat(CORES.moletom, 0.66)));
  g.add(malha(casca, mat(CORES.capuzDentro, 0.85, { side: THREE.BackSide })));
  // a borda grossa e arredondada da abertura
  const pts = [];
  for (let i = 0; i < 60; i++) pts.push(naBorda(i * 6));
  const borda = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true), 90, 0.15, 7, true);
  g.add(malha(facetar(borda, 0.02, 12), mat(CORES.moletom, 0.66)));
  // os dentes tortos em volta do rosto (ângulos medidos na folha oficial)
  const sorte = rng(5);
  [[34, 1], [57, 0.9], [102, 1.05], [128, 1.2], [168, 0.95], [202, 1], [222, 0.9], [318, 0.9], [345, 1]].forEach(([graus, tam], i) => {
    const a = graus * Math.PI / 180;
    const d = malha(caixa(0.28 * tam, 0.34 * tam, 0.22, 2, 0.05, 0.012, 30 + i), mat(CORES.dente, 0.5));
    d.position.copy(naBorda(graus, 0.1)); d.position.z += 0.04;
    d.rotation.z = a + Math.PI / 2 + (sorte() - 0.5) * 0.5;
    g.add(d);
  });
  // o olho grande, de pálpebra caída, olhando para o lado
  {
    const { p, n } = noCapuz(-0.62, 1.1, 0.75);
    const olho = new THREE.Group();
    olho.position.copy(p).addScaledVector(n, 0.12);
    naNormal(olho, n.clone().add(new THREE.Vector3(0.1, -0.2, 1.4)).normalize());
    olho.scale.setScalar(1.12);
    olho.add(malha(new THREE.SphereGeometry(0.37, 32, 20), mat(CORES.olho, 0.35)));
    const pupila = malha(new THREE.SphereGeometry(0.12, 20, 12), mat(CORES.preto, 0.3));
    const dir = new THREE.Vector3(0.45, -0.12, 0.88).normalize();
    pupila.position.copy(dir).multiplyScalar(0.33); pupila.scale.set(1, 1, 0.45);
    pupila.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), dir);
    olho.add(pupila);
    const tampa = 1.36;
    olho.add(malha(facetar(new THREE.SphereGeometry(0.395, 22, 10, 0, Math.PI * 2, 0, tampa), 0.01, 13), mat(CORES.moletom, 0.6)));
    const linha = malha(new THREE.TorusGeometry(0.395 * Math.sin(tampa), 0.028, 8, 40), mat(CORES.preto, 0.4));
    linha.rotation.x = Math.PI / 2; linha.position.y = 0.395 * Math.cos(tampa); olho.add(linha);
    const contorno = malha(new THREE.TorusGeometry(0.365, 0.024, 8, 40), mat(CORES.preto, 0.4));
    contorno.position.z = -0.02; olho.add(contorno);
    const orbita = malha(facetar(new THREE.TorusGeometry(0.41, 0.09, 7, 22), 0.012, 14), mat(CORES.moletom, 0.66));
    orbita.position.z = -0.08; olho.add(orbita);
    g.add(olho);
  }
  // o curativo em X no lugar do olho menor
  {
    const { p, n } = noCapuz(0.6, 0.8, 0.95);
    const cur = new THREE.Group(); cur.position.copy(p).addScaledVector(n, 0.035); naNormal(cur, n);
    cur.scale.setScalar(1.1);
    const tex = texturaCurativo();
    for (const ang of [Math.PI / 4, -Math.PI / 4]) {
      const fita = malha(new RoundedBoxGeometry(0.74, 0.23, 0.035, 2, 0.015),
        [mat(CORES.curativo), mat(CORES.curativo), mat(CORES.curativo), mat(CORES.curativo), mat('#FFFFFF', 0.55, { map: tex }), mat(CORES.curativo)]);
      fita.rotation.z = ang + 0.12; fita.position.z = ang > 0 ? 0 : 0.012; cur.add(fita);
    }
    const alm = malha(new RoundedBoxGeometry(0.21, 0.21, 0.05, 2, 0.02), mat(CORES.almofada, 0.6));
    alm.rotation.z = 0.12; alm.position.z = 0.025; cur.add(alm);
    g.add(cur);
  }
  // as costuras verde-escuras: a "escada" no alto e dois X do lado
  const costura = mat(CORES.costura, 0.55);
  const ponto = (comp, larg) => malha(new RoundedBoxGeometry(larg, comp, 0.05, 1, 0.02), costura);
  {
    const sup = [];
    for (let i = 0; i <= 6; i++) { const t = i / 6; sup.push(noCapuz(0.03, 0.75 + 0.85 * t, 0.95 - 0.75 * t)); }
    for (let i = 0; i < sup.length - 1; i++) {
      const a = sup[i].p, b = sup[i + 1].p, meio = a.clone().add(b).multiplyScalar(0.5);
      const s = ponto(a.distanceTo(b) + 0.02, 0.065);
      s.position.copy(meio).addScaledVector(sup[i].n, 0.02);
      const eixoY = b.clone().sub(a).normalize();
      const eixoX = new THREE.Vector3().crossVectors(eixoY, sup[i].n).normalize();
      const eixoZ = new THREE.Vector3().crossVectors(eixoX, eixoY);
      s.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(eixoX, eixoY, eixoZ));
      g.add(s);
    }
    for (const i of [1, 3, 5]) {
      const { p, n } = sup[i];
      const s = ponto(0.26, 0.06); s.position.copy(p).addScaledVector(n, 0.025); naNormal(s, n); s.rotateZ(Math.PI / 2); g.add(s);
    }
  }
  for (const [dx, dy, dz] of [[-1.35, 0.85, 0.6], [-1.5, 0.55, 0.55]]) {
    const { p, n } = noCapuz(dx, dy, dz);
    for (const ang of [Math.PI / 4, -Math.PI / 4]) {
      const s = ponto(0.3, 0.062); s.position.copy(p).addScaledVector(n, 0.025); naNormal(s, n); s.rotateZ(ang); g.add(s);
    }
  }
  // o rasgo do lado: um buraco de bordas irregulares, com o escuro de dentro
  {
    const { p, n } = noCapuz(-1.7, 0.05, -0.25);
    const forma = (raio, semente, nPts, fundo = 0.55) => {
      const s = new THREE.Shape(), sr = rng(semente);
      for (let i = 0; i < nPts; i++) {
        const a = (i / nPts) * Math.PI * 2, rr = raio * (i % 2 ? fundo + sr() * 0.25 : 0.85 + sr() * 0.35);
        const px = Math.cos(a) * rr * 1.2, py = Math.sin(a) * rr;
        i ? s.lineTo(px, py) : s.moveTo(px, py);
      }
      return s;
    };
    const rasgo = new THREE.Group(); rasgo.position.copy(p).addScaledVector(n, 0.015); naNormal(rasgo, n);
    rasgo.rotateZ(0.3);
    rasgo.add(malha(new THREE.ShapeGeometry(forma(0.42, 3, 22, 0.62)), mat(CORES.rasgo, 0.9), false));
    const fundo = malha(new THREE.ShapeGeometry(forma(0.22, 4, 14, 0.7)), mat(CORES.rasgoFundo, 0.8), false);
    fundo.position.set(0.06, -0.15, 0.004); rasgo.add(fundo);
    g.add(rasgo);
  }
}

// ---------- o cabelo: pontas finas saindo pelo capuz ----------
// base (x, y, z), direção, comprimento, raio; y relativo ao pescoço
const PONTAS = [
  // franja: cai na frente da testa até a altura das sobrancelhas
  [-0.82, 1.9, 1.0, -0.4, -0.82, 0.42, 0.72, 0.22], [-0.56, 1.94, 1.03, -0.22, -0.88, 0.4, 0.8, 0.24],
  [-0.3, 1.96, 1.05, -0.08, -0.9, 0.4, 0.84, 0.24], [-0.04, 1.97, 1.05, 0.02, -0.91, 0.4, 0.86, 0.25],
  [0.22, 1.96, 1.05, 0.12, -0.9, 0.4, 0.84, 0.24], [0.48, 1.94, 1.03, 0.25, -0.88, 0.4, 0.8, 0.24],
  [0.76, 1.9, 1.0, 0.42, -0.82, 0.42, 0.7, 0.22],
  // segunda camada, mais curta e mais para a frente
  [-0.68, 2.02, 1.08, -0.3, -0.6, 0.75, 0.62, 0.22], [-0.24, 2.06, 1.1, -0.1, -0.58, 0.8, 0.66, 0.23],
  [0.2, 2.06, 1.1, 0.12, -0.6, 0.79, 0.66, 0.23], [0.64, 2.02, 1.08, 0.32, -0.6, 0.74, 0.62, 0.22],
  [-0.45, 2.14, 1.0, -0.25, -0.1, 0.96, 0.58, 0.21], [0.45, 2.14, 1.0, 0.25, -0.1, 0.96, 0.58, 0.21],
  [0.0, 2.16, 1.02, 0.0, -0.15, 0.99, 0.6, 0.22],
  // dos lados do rosto, saindo pela abertura
  [-0.9, 1.75, 0.85, -0.85, -0.4, 0.35, 0.7, 0.2], [0.9, 1.75, 0.85, 0.85, -0.4, 0.35, 0.7, 0.2],
  [-0.95, 1.48, 0.8, -0.9, -0.6, 0.25, 0.58, 0.18], [0.95, 1.48, 0.8, 0.9, -0.6, 0.25, 0.58, 0.18],
  [-0.88, 2.0, 0.85, -0.8, 0.2, 0.55, 0.62, 0.2], [0.88, 2.0, 0.85, 0.8, 0.2, 0.55, 0.62, 0.2],
  // para cima, enchendo o alto da abertura
  [-0.5, 2.18, 0.85, -0.35, 0.6, 0.72, 0.6, 0.21], [0.0, 2.22, 0.88, 0.0, 0.6, 0.8, 0.62, 0.23],
  [0.5, 2.18, 0.85, 0.35, 0.6, 0.72, 0.6, 0.21],
];

function cabelo(g) {
  const m = mat(CORES.cabelo, 0.55), sorte = rng(21);
  const tampa = malha(caixa(1.98, 0.62, 1.8, 2, 0.22, 0.035, 22), m);
  tampa.position.set(0, 1.74, 0.04); g.add(tampa);
  PONTAS.forEach(([x, y, z, dx, dy, dz, comp, raio], i) => {
    const geo = new THREE.ConeGeometry(raio, comp, 3, 1);
    geo.rotateY(sorte() * Math.PI); geo.translate(0, comp / 2, 0);
    const p = malha(facetar(geo, 0.012, 40 + i), m);
    const base = new THREE.Vector3(x + (sorte() - 0.5) * 0.06, y - 0.16, z);
    const dir = new THREE.Vector3(dx + (sorte() - 0.5) * 0.15, dy, dz).normalize();
    let escala = 0.9 + sorte() * 0.25;
    while (escala > 0.3 && furaCapuz(base.clone().addScaledVector(dir, comp * escala))) escala *= 0.9;
    p.position.copy(base); apontar(p, dir); p.scale.y = escala;
    g.add(p);
  });
}

// ---------- o corpo ----------
export function criarKromo({ zumbi = false, rosto = null, pose = {} } = {}) {
  const pele = zumbi ? CORES.peleZumbi : CORES.pele;
  const k = new THREE.Group(); k.name = 'kromo';
  const corpo = new THREE.Group(); k.add(corpo);
  const moletom = mat(CORES.moletom, 0.66);

  const tronco = malha(caixa(2.45, 2.45, 1.45, 2, 0.34, 0.06, 1), moletom);
  tronco.position.set(0, 4.12, 0); corpo.add(tronco);
  const bolsoForma = new THREE.Shape([new THREE.Vector2(-0.8, 0), new THREE.Vector2(0.8, 0), new THREE.Vector2(0.62, 0.78), new THREE.Vector2(-0.62, 0.78)]);
  const bolso = malha(facetar(new THREE.ExtrudeGeometry(bolsoForma, { depth: 0.04, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.035, bevelSegments: 2 }), 0.012, 2), moletom);
  bolso.position.set(0, 3.12, 0.68); corpo.add(bolso);
  for (const s of [-1, 1]) {
    const cordao = malha(new THREE.CylinderGeometry(0.048, 0.048, 0.85, 10), mat('#1A1A1A', 0.5));
    cordao.position.set(s * 0.3, 4.72, 0.75); cordao.rotation.z = s * 0.05; corpo.add(cordao);
    const ponta = malha(new THREE.CylinderGeometry(0.066, 0.066, 0.17, 10), mat('#2B2B2B', 0.4));
    ponta.position.set(s * 0.32, 4.27, 0.75); corpo.add(ponta);
  }

  const membros = {};
  for (const s of [1, -1]) { // 1: o lado esquerdo do personagem (+x)
    const ombro = new THREE.Group(); ombro.position.set(s * 1.64, 5.05, 0); ombro.rotation.z = s * 0.07;
    const manga = malha(caixa(0.9, 1.9, 1.0, 2, 0.34, 0.055, 10 + s), moletom); manga.position.y = -0.68;
    const punho = malha(caixa(0.93, 0.5, 1.02, 2, 0.12, 0.025, 12 + s), mat(CORES.punho, 0.75)); punho.position.y = -1.82;
    const mao = malha(caixa(0.78, 0.7, 0.85, 2, 0.13, 0.012, 14 + s), mat(pele, 0.55)); mao.position.y = -2.42;
    ombro.add(manga, punho, mao); corpo.add(ombro);
    membros[s > 0 ? 'bracoE' : 'bracoD'] = ombro;

    const quadril = new THREE.Group(); quadril.position.set(s * 0.6, 2.95, 0);
    const perna = malha(caixa(1.2, 2.2, 1.24, 3, 0.3, 0.085, 16 + s), mat(CORES.calca, 0.85)); perna.position.y = -1.05;
    const barra = malha(caixa(1.24, 0.36, 1.28, 2, 0.15, 0.045, 18 + s), mat(CORES.calca, 0.85)); barra.position.y = -2.05;
    const tenis = malha(caixa(1.26, 0.7, 1.95, 3, 0.3, 0.022, 20 + s), mat(CORES.tenis, 0.5)); tenis.position.set(0, -2.43, 0.25);
    const sola = malha(caixa(1.36, 0.24, 2.06, 2, 0.1, 0.008, 22 + s), mat(CORES.sola, 0.55)); sola.position.set(0, -2.83, 0.25);
    quadril.add(perna, barra, tenis, sola);
    const cadarco = mat('#F7F7F5', 0.5);
    for (const dz of [0.66, 0.8]) {
      const c = malha(new RoundedBoxGeometry(0.62, 0.05, 0.06, 1, 0.02), cadarco); c.position.set(0, -2.07, dz + 0.08); c.rotation.y = 0.12; quadril.add(c);
    }
    for (const lado of [-1, 1]) {
      const laco = malha(new THREE.TorusGeometry(0.11, 0.032, 6, 14), cadarco);
      laco.position.set(lado * 0.12, -2.03, 0.8); laco.rotation.set(Math.PI / 2 - 0.4, 0, lado * 0.6); quadril.add(laco);
    }
    corpo.add(quadril);
    membros[s > 0 ? 'pernaE' : 'pernaD'] = quadril;
  }

  const pescoco = new THREE.Group(); pescoco.position.set(0, 5.15, 0); corpo.add(pescoco);
  const cabeca = malha(new RoundedBoxGeometry(1.9, 1.75, 1.7, 5, 0.28), mat(pele, 0.5));
  cabeca.position.set(0, 0.92, 0.02); pescoco.add(cabeca);
  const face = new THREE.Mesh(new THREE.PlaneGeometry(PLANO, PLANO),
    new THREE.MeshStandardMaterial({ map: texturaRosto(rosto || (zumbi ? 'zumbi' : 'feliz'), pele), transparent: true, alphaTest: 0.05, roughness: 0.45, polygonOffset: true, polygonOffsetFactor: -2 }));
  face.position.set(0, 0.92, 0.02 + 1.7 / 2 + 0.004); face.receiveShadow = true; pescoco.add(face);
  cabelo(pescoco);
  capuz(pescoco);
  membros.cabeca = pescoco; membros.corpo = corpo;

  for (const [nome, rot] of Object.entries(pose)) {
    if (membros[nome]) membros[nome].rotation.set(...rot);
  }
  return k;
}
