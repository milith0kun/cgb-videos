#!/usr/bin/env node
// Detecta qué agente ejecuta VideosCGB (Antigravity, Claude Code, Codex o CLI manual)
// y determina qué herramienta usar para cada tipo de recurso visual.
//
//   npm run entorno
//   node herramientas/entorno.mjs --agente antigravity

const AGENTES_VALIDOS = ['antigravity', 'claude', 'codex', 'desconocido'];

const PERFILES = {
  antigravity: {
    capacidades: { imagenesNativas: true },
    recursos: {
      imagenes: 'antigravity-image-generator',
      edicionImagenes: 'antigravity-image-generator',
      video: 'google-flow',
      recortePersona: 'recortar-local',
      recorteObjeto: 'recortar-objeto-local',
      voz: 'deepgram',
    },
    nota: 'Antigravity detectado: genera y edita imágenes directamente con el subagente image-generator (en assets/imagenes/); reserva Google Flow para clips de video en movimiento.',
  },
  claude: {
    capacidades: { imagenesNativas: false },
    recursos: {
      imagenes: 'google-flow',
      edicionImagenes: 'google-flow',
      video: 'google-flow',
      recortePersona: 'recortar-local',
      recorteObjeto: 'recortar-objeto-local',
      voz: 'deepgram',
    },
    nota: 'Claude Code detectado: sin generador nativo de imágenes; usa Google Flow para imágenes y clips de video.',
  },
  codex: {
    capacidades: { imagenesNativas: false },
    recursos: {
      imagenes: 'google-flow',
      edicionImagenes: 'google-flow',
      video: 'google-flow',
      recortePersona: 'recortar-local',
      recorteObjeto: 'recortar-objeto-local',
      voz: 'deepgram',
    },
    nota: 'Codex detectado: sin generador nativo de imágenes; usa Google Flow para imágenes y clips de video.',
  },
  desconocido: {
    capacidades: { imagenesNativas: false },
    recursos: {
      imagenes: 'google-flow',
      edicionImagenes: 'google-flow',
      video: 'google-flow',
      recortePersona: 'recortar-local',
      recorteObjeto: 'recortar-objeto-local',
      voz: 'deepgram',
    },
    nota: 'Entorno CLI manual o agente no identificado: usa Google Flow para imágenes y clips de video (o indica --agente antigravity si trabajas en Antigravity).',
  },
};

function normalizarAgente(valor) {
  if (!valor) return null;
  const v = String(valor).trim().toLowerCase();
  if (v === 'agy' || v === 'antigravity') return 'antigravity';
  if (v === 'claude' || v === 'claude-code' || v === 'claudecode') return 'claude';
  if (v === 'codex' || v === 'openai-codex') return 'codex';
  if (v === 'desconocido' || v === 'manual' || v === 'cli') return 'desconocido';
  throw Error(`Agente desconocido: ${valor}. Usa: ${AGENTES_VALIDOS.join(', ')}.`);
}

function detectarPorVariables(env) {
  const tiene = (...claves) => claves.some(k => Boolean(env[k]));
  if (tiene('ANTIGRAVITY_AGENT', 'ANTIGRAVITY_CONVERSATION_ID', 'ANTIGRAVITY_APP_DATA_DIR', 'ANTIGRAVITY_LS_VERSION', 'AGY_REQUIRE_AUTHENTICATED_UI_BOOTSTRAP')) {
    return 'antigravity';
  }
  if (tiene('CLAUDECODE', 'CLAUDE_CODE_ENTRYPOINT', 'CLAUDE_CODE', 'CLAUDE_CODE_SESSION_ID')) {
    return 'claude';
  }
  if (tiene('CODEX_CI', 'CODEX_SANDBOX', 'CODEX_THREAD_ID', 'CODEX_MANAGED_BY_NPM', 'OPENAI_CODEX')) {
    return 'codex';
  }
  return 'desconocido';
}

export function detectarEntorno({ env = process.env, agente = null } = {}) {
  let elegido;
  let origen;
  if (agente) {
    elegido = normalizarAgente(agente);
    origen = 'flag';
  } else if (env.VIDEOSCGB_AGENTE) {
    elegido = normalizarAgente(env.VIDEOSCGB_AGENTE);
    origen = 'env';
  } else {
    elegido = detectarPorVariables(env);
    origen = 'auto';
  }
  const perfil = PERFILES[elegido];
  return {
    agente: elegido,
    origen,
    capacidades: { ...perfil.capacidades },
    recursos: { ...perfil.recursos },
    nota: perfil.nota,
  };
}

if (import.meta.url === `file://${process.argv[1]?.replace(/\\/g, '/')}` || process.argv[1]?.endsWith('entorno.mjs')) {
  try {
    const args = process.argv.slice(2);
    let agente = null;
    for (let i = 0; i < args.length; i++) {
      if (args[i] === '--agente') {
        if (!args[i + 1] || args[i + 1].startsWith('--')) throw Error('Falta valor para --agente');
        agente = args[++i];
      } else {
        throw Error(`Opción desconocida: ${args[i]}`);
      }
    }
    console.log(JSON.stringify(detectarEntorno({ agente }), null, 2));
  } catch (e) {
    console.error(e.message);
    process.exitCode = 1;
  }
}
