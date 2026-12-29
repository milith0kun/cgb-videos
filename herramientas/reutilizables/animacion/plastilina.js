// Plastilina: material con huellas de dedos, abolladuras suaves y «hervor» de stop motion.
import * as THREE from 'three';
export const uB = { value: 0 }; // cambia en cada fotograma de animación (12 por segundo)
export const RUIDO = `
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){return vn(p)*.5+vn(p*2.03)*.25+vn(p*4.1)*.125+vn(p*8.2)*.0625;}`;
export const HUELLA = `
vec3 relieve(vec3 n,vec3 pos,float h,float k){vec3 dx=dFdx(pos),dy=dFdy(pos);vec3 r1=cross(dy,n),r2=cross(n,dx);float d=dot(dx,r1);vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2);return normalize(abs(d)*n-k*g);}
float huella(vec3 p){vec3 b=floor(p+.5),i0=b-1.;float h=0.;for(int k=0;k<8;k++){vec3 c=i0+vec3(float(k&1),float((k>>1)&1),float((k>>2)&1));float q=h31(c+3.7);if(q<.38)continue;
 vec3 o=c+.2+.6*vec3(h31(c+1.),h31(c+2.3),h31(c+5.1));vec3 d=(p-o)*vec3(1.,.72+q*.4,.9);float r=length(d);if(r>.62)continue;float w=smoothstep(.62,.34,r);
 float f=length(d+vec3(.14*q,.2,-.1))*62.+vn(p*7.)*3.2;h+=w*(sin(f)*.0042*smoothstep(1.9,.5,fwidth(f))-.02*w);}return h;}
float barro(vec3 p){return fbm(p*1.15)*.13+vn(p*4.3)*.012+huella(p*1.25);}`;
let n = 0;
// plasti({color, esc: tamaño del detalle, rel: fuerza del relieve, frag, vert, u, brillo})
export function plasti({ esc = 1, rel = 1, hervor = .014, frag = '', vert = '', vertCab = '', u = {}, clave = '', luz = 0, ...m } = {}) {
  const mat = new THREE.MeshPhysicalMaterial({ roughness: .58, clearcoat: .16, clearcoatRoughness: .5, sheen: .3, sheenRoughness: .6, sheenColor: new THREE.Color(m.color ?? 0xffffff).lerp(new THREE.Color(0xffffff), .35), envMapIntensity: .8, ...m });
  mat.userData.uLuz = { value: luz };
  mat.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uB, uLuz: mat.userData.uLuz }, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nvarying vec3 vR;uniform float uB;${vertCab}` + RUIDO)
      .replace('#include <begin_vertex>', `vec3 transformed=position;vR=position*${esc.toFixed(3)};
        #ifdef USE_INSTANCING
        vR+=vec3(float(gl_InstanceID%37)*1.7,float(gl_InstanceID%11)*2.3,0.);
        #endif
        transformed+=normal*(vn(vR*2.2+uB*7.13)-.5)*${(hervor * 2 / Math.max(esc, .4)).toFixed(4)};${vert}`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vR;uniform float uLuz;float alt;${clave ? '/*' + clave + '*/' : ''}` + RUIDO + HUELLA + (u.cab || ''))
      .replace('#include <color_fragment>', `#include <color_fragment>
        {float mz=fbm(vR*1.7+4.);diffuseColor.rgb*=.86+.3*mz;} alt=barro(vR)*${(rel / esc).toFixed(4)};${frag}`)
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal=relieve(normal,-vViewPosition,alt,1.);')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*uLuz;');
  };
  const k = 'pl' + [esc, rel, hervor, clave || (frag || vert ? ++n : '')].join('|'); mat.customProgramCacheKey = () => k; return mat;
}
