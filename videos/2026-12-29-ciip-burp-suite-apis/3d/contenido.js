// TODO lo que cambia de un video a otro. Los textos son de ejemplo: reescribirlos siempre con datos confirmados.
export default {
  marca:'ciip',            // geomina | ciip | biomedic | cgb (la pone nuevo.mjs)
  fondo:'estudio',               // 'mina' o 'estudio' (ciclorama liso para cualquier tema)
  personaje:{},               // {casco:false, tiras:false, chaleco:0xf4f6f7, ropa:0x12435f, piel:0xf0b28c, pelo:0x3a2822}
  gancho:[{t:'¿TU PREGUNTA'},{t:'GANCHO',lima:1},{t:'VA AQUÍ?'}],
  cartel:{etiqueta:'TALLER GRATUITO · EN VIVO',titulo:['NOMBRE DEL','PROGRAMA'],sub:['SEGUNDA LÍNEA','DEL TEMA'],destaca:'HERRAMIENTA',dia:'08',fecha:['VIERNES','DE ENERO','DEL 2027'],
    docente:{foto:'',nombre:'Nombre del docente',cargo:['Especialidad','del docente']}},   // foto: '../assets/docente-recorte.png' (PNG sin fondo)
  cta:{a:'INSCRÍBETE',b:'GRATIS',lema:''},
  // segundos de cada bloque. Con voz, usar palabra('...') en film.js en lugar de números fijos.
  tiempos:{detona:.17,segunda:1.9,revela:4.2,cta:9.6,salto:10.3}
}
