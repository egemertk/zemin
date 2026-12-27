import {WebGLRenderer,Scene,PerspectiveCamera,Mesh,Group,BufferGeometry,Float32BufferAttribute,MeshPhysicalMaterial,MeshBasicMaterial,DirectionalLight,PMREMGenerator,SphereGeometry,TorusGeometry,PlaneGeometry,BoxGeometry,IcosahedronGeometry,BackSide,DoubleSide,Color,NeutralToneMapping,PCFSoftShadowMap,CircleGeometry,ShadowMaterial,Vector3,LatheGeometry,Vector2} from "three";
import {mergeVertices} from "three/examples/jsm/utils/BufferGeometryUtils.js";
const r=new WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});r.setSize(1536,1536);r.toneMapping=NeutralToneMapping;r.toneMappingExposure=1.08;r.shadowMap.enabled=true;r.shadowMap.type=PCFSoftShadowMap;document.body.append(r.domElement);
/* stüdyo: karanlık oda, büyük yumuşak ışık kutuları */
const env=new Scene;env.add(new Mesh(new SphereGeometry(20,32,16),new MeshBasicMaterial({color:"#9a7f55",side:BackSide})));
const box=(w,h,x,y,z,c,i)=>{const m=new Mesh(new PlaneGeometry(w,h),new MeshBasicMaterial({color:new Color(c).multiplyScalar(i),side:DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);env.add(m)};
box(7,9,-8,5,6,"#fff3dc",9);box(3,10,9,3,4,"#ffd9a0",7);box(12,5,0,11,0,"#ffffff",7);box(10,2.2,0,-6,8,"#e0b070",1.1);box(2.2,9,-10,1,-5,"#8fc6ff",6);box(16,7,0,-1.5,12,"#ffedc8",1.35);box(3.2,8,-3.4,2.5,11.5,"#fff6e4",5);box(1.2,8,3.6,2.5,11.5,"#fff0d0",3.4);
const E=new PMREMGenerator(r).fromScene(env,.015).texture,s=new Scene;s.environment=E;s.environmentIntensity=.9;
const gold=new MeshPhysicalMaterial({color:"#ffcf5c",metalness:1,roughness:.2,clearcoat:.4,clearcoatRoughness:.1}),gold2=new MeshPhysicalMaterial({color:"#eeb03c",metalness:1,roughness:.36});
const C=new Group,N=5,R=1,TK=.05,PI=Math.PI;
const hh=t=>{let x=((t/(2*PI)*N)%1+1)%1;x=Math.abs(x-.0)<.5?x:1-x;const u=1-x*2;return .62+.74*Math.pow(Math.max(0,u),1.55)};
const rad=y=>R+.2*Math.pow(Math.max(0,y),1.5);
{const A=720,P=[];const nO=26,nC=8,loop=t=>{const h=hh(t),L=[];for(let i=0;i<=nO;i++)L.push([rad(h*i/nO)+TK,h*i/nO]);for(let i=1;i<nC;i++){const a=PI*i/nC;L.push([rad(h)+Math.cos(a)*TK,h+Math.sin(a)*TK*.9])}for(let i=nO;i>=0;i--)L.push([rad(h*i/nO)-TK,h*i/nO]);L.push([R+TK,0]);return L};
 const I=[];let M;for(let a=0;a<=A;a++){const t=a/A*2*PI,L=loop(t);M=L.length;for(const[q,y]of L)P.push(Math.sin(t)*q,y,Math.cos(t)*q)}for(let a=0;a<A;a++)for(let i=0;i<M-1;i++){const p=a*M+i,q=p+M;I.push(p,q,p+1,q,q+1,p+1)}
 let g=new BufferGeometry;g.setAttribute("position",new Float32BufferAttribute(P,3));g.setIndex(I);g=mergeVertices(g,1e-5);g.computeVertexNormals();C.add(new Mesh(g,gold))}
const tor=(q,w,y,m=gold,sy=1)=>{const g=new TorusGeometry(q,w,28,160);g.rotateX(PI/2);const o=new Mesh(g,m);o.scale.y=sy;o.position.y=y;C.add(o)};
tor(1.075,.085,.02);tor(1.1,.06,.44);{const g=new LatheGeometry([[1.055,.05],[1.085,.12],[1.09,.24],[1.095,.38]].map(q=>new Vector2(...q)),160);C.add(new Mesh(g,gold2))}
const beads=48;for(let i=0;i<beads;i++){const t=i/beads*2*PI,b=new Mesh(new SphereGeometry(.026,12,10),gold);b.position.set(Math.sin(t)*1.165,.44,Math.cos(t)*1.165);C.add(b)}
const gem=c=>new MeshPhysicalMaterial({color:c,metalness:.15,roughness:.06,clearcoat:1,clearcoatRoughness:.02,emissive:c,emissiveIntensity:.28,flatShading:true,envMapIntensity:1.5}),GB=gem("#1787d8"),GA=gem("#ffb01a"),GR=gem("#e0245e"),pearl=new MeshPhysicalMaterial({color:"#fff4e2",roughness:.18,clearcoat:1,sheen:.4});
const setG=(t,y,q,sz,m,sx=1,sy=1)=>{const g=new Group;const j=new Mesh(new IcosahedronGeometry(sz,1),m);j.scale.set(sx,sy,.55);j.position.z=.03;const f=new TorusGeometry(sz*1.03,sz*.17,16,48),e=new Mesh(f,gold);e.scale.set(sx,sy,1);g.add(j,e);g.position.set(Math.sin(t)*q,y,Math.cos(t)*q);g.rotation.y=t;C.add(g)};
for(let i=0;i<N;i++){const t=i/N*2*PI,h=hh(t),b=new Mesh(new SphereGeometry(.125,40,28),pearl);b.position.set(Math.sin(t)*rad(h+.05),h+.13,Math.cos(t)*rad(h+.05));C.add(b);const k=new Mesh(new TorusGeometry(.06,.028,14,40),gold);k.geometry.rotateX(PI/2);k.position.set(Math.sin(t)*rad(h),h+.03,Math.cos(t)*rad(h));C.add(k);
 setG(t,.74,rad(.74)+.045,.135,[GR,GB,GR,GR,GB][i],.86,1.18)}
const BG=[GB,GR];for(let i=0;i<16;i++){const t=(i+.5)/16*2*PI;setG(t,.235,1.09,.085,BG[(i+1)%2],1,1)}
C.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});C.rotation.y=0;C.rotation.x=0;s.add(C);
const d=new DirectionalLight("#fff0d4",2.2);d.position.set(-3.2,5.5,4.5);d.castShadow=true;d.shadow.mapSize.set(2048,2048);d.shadow.radius=6;d.shadow.normalBias=.03;Object.assign(d.shadow.camera,{left:-2.2,right:2.2,top:2.2,bottom:-2.2});s.add(d);const d2=new DirectionalLight("#79b8ff",1.6);d2.position.set(4,2.5,-4);s.add(d2);
const fl=new Mesh(new PlaneGeometry(12,12),new ShadowMaterial({opacity:.42}));fl.rotation.x=-PI/2;fl.position.y=-.075;fl.receiveShadow=true;
const cam=new PerspectiveCamera(24,1,.1,50);window.TAC=(el=.27,di=7.6,ty=.66,roll=0)=>{cam.position.set(0,ty+Math.sin(el)*di,Math.cos(el)*di);cam.lookAt(0,ty,0);C.rotation.z=roll;r.render(s,cam);return r.domElement.toDataURL()};window.HAZ=1;
