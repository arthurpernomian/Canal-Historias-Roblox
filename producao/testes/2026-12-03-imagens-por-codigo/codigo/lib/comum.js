// Peças comuns do render 3D por código: sorteio com semente, facetas low-poly,
// materiais e o render (com supersampling, oclusão de ambiente e tom neutro).
import * as THREE from 'three';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

export function rng(semente) { // mulberry32: o mesmo sorteio toda vez
  let a = semente >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Mexe um pouco cada vértice e deixa cada triângulo com a sua face plana:
// o visual "low-poly" das imagens oficiais.
export function facetar(geo, quanto, semente = 7) {
  const limpa = new THREE.BufferGeometry();
  limpa.setAttribute('position', geo.getAttribute('position').clone());
  if (geo.index) limpa.setIndex(geo.index.clone());
  const g = mergeVertices(limpa, 1e-3);
  const p = g.attributes.position, r = rng(semente);
  for (let i = 0; i < p.count; i++) {
    p.setXYZ(i, p.getX(i) + (r() - 0.5) * 2 * quanto, p.getY(i) + (r() - 0.5) * 2 * quanto,
      p.getZ(i) + (r() - 0.5) * 2 * quanto);
  }
  const n = g.toNonIndexed();
  n.computeVertexNormals();
  return n;
}

export function mat(cor, rugosidade = 0.62, extra = {}) {
  return new THREE.MeshStandardMaterial({ color: cor, roughness: rugosidade, metalness: 0, ...extra });
}

export function malha(geo, material, sombra = true) {
  const m = new THREE.Mesh(geo, material);
  m.castShadow = sombra;
  m.receiveShadow = true;
  return m;
}

// Põe o eixo +Y de um objeto apontando na direção dada.
export function apontar(obj, direcao) {
  obj.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), direcao.clone().normalize());
}

export function criarRender({ W, H, escala = 2, alpha = false, ao = null, exposicao = 1, ambiente = 0.45 }) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha });
  renderer.setPixelRatio(1);
  renderer.setSize(W * escala, H * escala);
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.toneMappingExposure = exposicao;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  if (alpha) renderer.setClearColor(0x000000, 0);
  document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = ambiente;

  function render(camera) {
    const t0 = performance.now();
    if (ao && !alpha) {
      const rt = new THREE.WebGLRenderTarget(W * escala, H * escala, { type: THREE.HalfFloatType, samples: 4 });
      const composer = new EffectComposer(renderer, rt);
      composer.setPixelRatio(1);
      composer.setSize(W * escala, H * escala);
      composer.addPass(new RenderPass(scene, camera));
      const gtao = new GTAOPass(scene, camera, W * escala, H * escala);
      gtao.updateGtaoMaterial({ radius: ao.raio, distanceExponent: 1, thickness: ao.espessura ?? 1, scale: 1, samples: 16 });
      gtao.blendIntensity = ao.forca ?? 1;
      composer.addPass(gtao);
      composer.addPass(new OutputPass());
      composer.render();
    } else {
      renderer.render(scene, camera);
    }
    window.__info = { ms: Math.round(performance.now() - t0), w: W * escala, h: H * escala };
    window.__pronto = true;
  }
  return { renderer, scene, render };
}
