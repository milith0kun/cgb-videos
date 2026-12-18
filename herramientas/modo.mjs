// Orientación local para la CLI. El agente decide por la intención y puede pasar
// --tipo y --marca explícitos. Nunca se consulta una campaña al clasificar texto.
const normalizar = texto => texto.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().trim();
const instituciones = ['ciip', 'geomina', 'biomedic'];
const marcas = new Map([
  ['cgb academy', 'cgb'], ['ciip latam', 'ciip'], ['geomina latam', 'geomina'], ['biomedic learning', 'biomedic'],
]);
const motores = {
  grabacion: { motor: 'HyperFrames', skill: 'edicion-presentador' },
  promo: { motor: 'HyperFrames', skill: 'hyperframes' },
  explicativo: { motor: 'Viegas', skill: 'videos-explicativos-claude' },
  collage: { motor: 'Remotion', skill: 'director-de-collage' },
};

function detectarTipo(texto) {
  if (/\b(grabacion(?:es)?|grabad[oa]s?|presentador(?:a)?|tomas? (?:en bruto|de camara)|persona (?:hablando|que habla)|(?:editar?|edicion de) (?:el |los |este |estos |mis? |\d+ )*videos?)\b/.test(texto)) return 'grabacion';
  if (/\b(collage|remotion|(?:fotos|imagenes|recortes|historia) (?:por|en) capas)\b/.test(texto)) return 'collage';
  if (/\b(promo|promocion(?:al|ar|a)?|anuncios?|publicidad|campana|vender|vende|matriculas?|inscripciones|hyperframes)\b/.test(texto)) return 'promo';
  if (/\b(explica(?:r|me|tiv[oa])?|explique|explicacion|ensena(?:r|me)?|(?:video|reel) educativo|como (?:funciona\w*|se|ocurr\w*)|por que|que es|viegas)\b/.test(texto)) return 'explicativo';
  return 'promo';
}

export function resolverModo(idea, opciones = {}) {
  const texto = normalizar(idea);
  const presentes = instituciones.filter(id => new RegExp('\\b' + id + '\\b').test(texto));
  const sugerida = presentes.length === 1 ? presentes[0] : 'cgb';
  const solicitada = normalizar(opciones.marca || sugerida);
  const marca = marcas.get(solicitada) ?? solicitada;
  if (!['cgb', ...instituciones].includes(marca)) throw Error('Marca desconocida: usa cgb, ciip, geomina o biomedic.');
  if (opciones.tipo && opciones.modo) throw Error('Indica solo --tipo o --modo.');
  const pedido = normalizar(opciones.tipo || opciones.modo || 'auto');
  const tipo = ['auto', 'automatico'].includes(pedido) ? detectarTipo(texto) : pedido;
  if (!Object.hasOwn(motores, tipo)) throw Error('Tipo inválido: auto, promo, grabacion, explicativo o collage.');
  const plan = { marca, tipo, ...motores[tipo] };
  // Todo encargo para una campaña parte de lo ya publicado (regla permanente de AGENTS.md): se estudia antes del guion.
  if (/\b(meta|campanas?|pautas?|ads|facebook|instagram)\b/.test(texto)) {
    plan.skillPrevia = 'campanas-meta';
  }
  if (tipo === 'promo') {
    const ecosistema = marca === 'cgb' && (presentes.length === 3 || /\becosistema (?:de )?cgb\b/.test(texto));
    plan.plantilla = opciones.plantilla || 'vertical-promo';
    validarPlantilla(plan.plantilla, marca);
  } else if (tipo === 'grabacion') {
    if (opciones.plantilla) throw Error('--plantilla solo se aplica a promos.');
    plan.plantilla = 'grabacion';
  } else if (opciones.plantilla) {
    throw Error('--plantilla solo se aplica a promos.');
  }
  if (tipo === 'collage') plan.guia = 'kits/collage/INTEGRACION.md';
  return plan;
}

export function validarPlantilla(plantilla, marca) {
  if (!['vertical-promo', 'promo-premium', 'grabacion'].includes(plantilla)) throw Error('Plantilla desconocida.');
  if (plantilla === 'promo-premium' && marca !== 'cgb') throw Error('promo-premium se reserva al ecosistema CGB.');
}
