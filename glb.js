// Cargador para los GLB estáticos incluidos en esta demo (glTF 2.0, sin compresión).
// Conserva índices, geometría y colores; reconstruye normales suaves si el archivo no las incluye.
window.loadRamcesGLB=async function(url,signal){
  const response=await fetch(url,{signal});if(!response.ok)throw Error('GLB HTTP '+response.status);
  const data=await response.arrayBuffer(), view=new DataView(data);
  if(view.getUint32(0,true)!==0x46546c67||view.getUint32(4,true)!==2||view.getUint32(8,true)!==data.byteLength)throw Error('GLB no válido');
  let doc,bin;
  for(let i=12;i<data.byteLength;){const len=view.getUint32(i,true),type=view.getUint32(i+4,true);i+=8;if(type===0x4e4f534a)doc=JSON.parse(new TextDecoder().decode(new Uint8Array(data,i,len)));if(type===0x004e4942)bin=i;i+=len;}
  if(!doc||bin===undefined)throw Error('GLB incompleto');
  const read=(id)=>{const a=doc.accessors[id],b=doc.bufferViews[a.bufferView],C={5126:Float32Array,5125:Uint32Array,5123:Uint16Array,5121:Uint8Array}[a.componentType],n={SCALAR:1,VEC3:3}[a.type];if(!C||!n||a.sparse||b.byteStride&&b.byteStride!==C.BYTES_PER_ELEMENT*n)throw Error('Accessor GLB no compatible');return new C(data,bin+(b.byteOffset||0)+(a.byteOffset||0),a.count*n);};
  const parts=[];let nv=0,ni=0,min=[Infinity,Infinity,Infinity],max=[-Infinity,-Infinity,-Infinity];
  for(const node of doc.nodes){if(node.mesh===undefined)continue;if(node.matrix||node.rotation||node.translation||node.scale)throw Error('Transformación no compatible');for(const prim of doc.meshes[node.mesh].primitives){if(prim.mode!==undefined&&prim.mode!==4)throw Error('Se requieren triángulos');const pos=read(prim.attributes.POSITION),ind=read(prim.indices),normal=prim.attributes.NORMAL===undefined?null:read(prim.attributes.NORMAL),color=doc.materials[prim.material]?.pbrMetallicRoughness?.baseColorFactor||[.82,.82,.82,1];parts.push({pos,ind,normal,color});nv+=pos.length/3;ni+=ind.length;for(let i=0;i<pos.length;i++){let k=i%3;min[k]=Math.min(min[k],pos[i]);max[k]=Math.max(max[k],pos[i]);}}}
  const center=min.map((x,i)=>(x+max[i])/2),scale=2.35/Math.max(...max.map((x,i)=>x-min[i]));const vertices=new Float32Array(nv*10),indices=new Uint32Array(ni);let vo=0,io=0;
  for(const {pos,ind,normal,color} of parts){const normals=normal||new Float32Array(pos.length);
    if(!normal)for(let t=0;t<ind.length;t+=3){const a=ind[t]*3,b=ind[t+1]*3,c=ind[t+2]*3,ux=pos[b]-pos[a],uy=pos[b+1]-pos[a+1],uz=pos[b+2]-pos[a+2],vx=pos[c]-pos[a],vy=pos[c+1]-pos[a+1],vz=pos[c+2]-pos[a+2],x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;normals[a]+=x;normals[a+1]+=y;normals[a+2]+=z;normals[b]+=x;normals[b+1]+=y;normals[b+2]+=z;normals[c]+=x;normals[c+1]+=y;normals[c+2]+=z;}
    for(let i=0;i<pos.length/3;i++){const j=i*3,k=(vo+i)*10,l=Math.hypot(normals[j],normals[j+1],normals[j+2])||1;for(let d=0;d<3;d++){vertices[k+d]=(pos[j+d]-center[d])*scale;vertices[k+3+d]=normals[j+d]/l;vertices[k+6+d]=color[d];}}
    for(let i=0;i<ind.length;i++)indices[io+i]=vo+ind[i];vo+=pos.length/3;io+=ind.length;
  }
  if(!nv||!ni)throw Error('Modelo sin geometría');return {vertices,indices};
};
