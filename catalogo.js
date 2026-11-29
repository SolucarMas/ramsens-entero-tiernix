// Catálogo de muestra: datos públicos de joyeriaramces.cl, no stock confirmado.
const ROOT='https://joyeriaramces.cl/';
const product=(id,name,category,type,detail,weight,size,img,model=null)=>({id,name,category,type,detail,weight,size,img:ROOT+'wp-content/uploads/'+img,source:ROOT+'producto/'+id+'/',model});
window.PRODUCTS=[
product('anillo-6','Solitario de amatista','Oro','Anillos','Oro 18k','1,38 g','N° 16','2023/08/1000396413-500x667.jpg','amethyst'),
product('anillo-7','Solitario de zafiro','Oro','Anillos','Oro 18k','4,5 g','N° 15','2023/08/1000396423-500x667.jpg','sapphire'),
product('anillo-34','Anillo de circones','Plata','Anillos','Plata italiana 925 · baño de rodio','3,1 g','N° 21','2023/11/1000533857-500x889.jpg','zircon'),
product('anillo-32','Corona de amatista','Plata','Anillos','Plata italiana 925','2,6 g','N° 16','2023/10/1000530261-500x889.jpg'),
product('anillo-5','Anillo rostro de Cristo','Oro','Anillos','Oro 18k','8 g','N° 23','2023/08/1000396381-500x667.jpg'),
product('anillo-35','Solitario de circón','Plata','Anillos','Plata italiana 925 · circón central 4 mm','3,5 g','N° 15','2023/11/1000533862-500x889.jpg'),
product('anillo-36','Anillo floral','Plata','Anillos','Plata italiana 925 · baño de rodio','3,6 g','N° 14','2023/11/1000533868-500x889.jpg'),
product('colgante-69','Medalla San Expedito','Plata','Colgantes','Plata italiana 925','2,5 g','2 cm','2023/11/1000548377-scaled.jpg','san-expedito'),
product('colgante-68','Colgante rostro de Cristo','Plata','Colgantes','Plata italiana 925','1,5 g','3 cm','2023/11/1000548374-scaled.jpg','cristo'),
{id:'colgante-serpiente-demo',name:'Colgante serpiente y pentagrama',category:'Plata',type:'Colgantes',detail:'Acabado plateado · material por confirmar',weight:null,size:null,img:'assets/photos/serpiente.jpg',source:ROOT+'tienda/',model:'serpiente',demo:true},
product('colgante-67','Colgante Virgen Niña','Plata','Colgantes','Plata italiana 925','1,9 g','3 cm','2023/11/1000548337-scaled.jpg'),
product('reloj','Festina esfera con circones','Relojería','Relojes','Festina',null,null,'2023/11/1000539902-500x889.jpg'),
product('reloj-2','Festina bicolor','Relojería','Relojes','Festina',null,null,'2023/11/1000539910-500x889.jpg')
];

// Modelos reconstruidos a partir de las fotografías de referencia.
for (const p of window.PRODUCTS) {
  if (['san-expedito','cristo','serpiente'].includes(p.model)) {
    p.glb = `assets/models/${p.model}.glb`;
    p.img = `assets/photos/${p.model}.jpg`;
  }
}
