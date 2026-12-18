#!/usr/bin/env node
// Crea un video nuevo a partir de una plantilla, con los logos y la fuente de la marca elegida.
//
// Uso (desde VideosCGB):
//   npm run nuevo -- <nombre> [--marca cgb|ciip|geomina|biomedic] [--plantilla vertical-promo]
//
// Ejemplo:
//   npm run nuevo -- promo-diplomado-mineria --marca geomina
//   → videos/2026-11-07-promo-diplomado-mineria/

import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { validarPlantilla } from "./modo.mjs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "..");

const MARCAS = {
  cgb: {
    nombre: "CGB Academy",
    logos: {
      "logo-vertical-color.png": "cgb-vertical-color.png",
      "logo-horizontal-blanco.png": "cgb-horizontal-blanco.png",
      "logo-isotipo.png": "cgb-isotipo-color.png",
    },
  },
  ciip: {
    nombre: "CIIP LATAM",
    logos: {
      "logo-vertical-color.png": "ciip-vertical-color.png",
      "logo-horizontal-blanco.png": "ciip-horizontal-cian-blanco.png",
      "logo-isotipo.png": "ciip-isotipo-cian.png",
    },
  },
  geomina: {
    nombre: "GEOMINA LATAM",
    logos: {
      "logo-vertical-color.png": "geomina-vertical-color.png",
      "logo-horizontal-blanco.png": "geomina-horizontal-blanco-cian.png",
      "logo-isotipo.png": "geomina-isotipo-color.png",
    },
  },
  biomedic: {
    nombre: "BIOMEDIC LEARNING",
    logos: {
      "logo-vertical-color.png": "biomedic-vertical-color.png",
      "logo-horizontal-blanco.png": "biomedic-horizontal-cian-blanco.png",
      "logo-isotipo.png": "biomedic-isotipo-cian.png",
    },
  },
};

function salir(msg) {
  console.error(msg);
  process.exit(1);
}

const args = process.argv.slice(2);
for (const arg of args) {
  if (arg.startsWith("--") && !["--marca", "--plantilla"].includes(arg)) {
    salir(`Opción no admitida por nuevo: ${arg}. Para seleccionar un modo usa npm run idea.`);
  }
}
const opt = (flag, def) => {
  const i = args.indexOf(flag);
  if (i < 0) return def;
  if (!args[i + 1] || args[i + 1].startsWith("--")) salir(`Falta valor para ${flag}`);
  return args[i + 1];
};
const nombre = args.find((a, i) => !a.startsWith("--") && !args[i - 1]?.startsWith("--"));
const marcaId = opt("--marca", "cgb").toLowerCase();
const plantillaId = opt("--plantilla", "vertical-promo");

if (!nombre) {
  const plantillas = readdirSync(join(RAIZ, "plantillas"), { withFileTypes: true }).filter(e => e.isDirectory()).map(e => e.name).join(", ");
  salir(
    `Uso: npm run nuevo -- <nombre> [--marca ${Object.keys(MARCAS).join("|")}] [--plantilla <${plantillas}>]`,
  );
}
if (!Object.hasOwn(MARCAS, marcaId)) salir(`Marca desconocida: ${marcaId}. Opciones: ${Object.keys(MARCAS).join(", ")}`);
const marca = MARCAS[marcaId];
try { validarPlantilla(plantillaId, marcaId); } catch (error) { salir(error.message); }
const origen = join(RAIZ, "plantillas", plantillaId);
if (!existsSync(origen)) salir(`No existe la plantilla: plantillas/${plantillaId}`);

const slug = nombre
  .normalize("NFD")
  .replace(/[̀-ͯ]/g, "")
  .toLowerCase()
  .replace(/[^a-z0-9]+/g, "-")
  .replace(/^-|-$/g, "");
if (!slug) salir("Nombre inválido");
const hoy = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Lima", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
const id = `${hoy}-${slug}`;
const destino = join(RAIZ, "videos", id);
if (existsSync(destino)) salir(`Ya existe: videos/${id}`);

// 1. Plantilla
cpSync(origen, destino, { recursive: true });
writeFileSync(join(destino, "guion", "voz.txt"), "");

// 2. Fuente de marca
mkdirSync(join(destino, "assets", "fonts"), { recursive: true });
cpSync(
  join(RAIZ, "marca", "fuentes", "Montserrat-Variable.ttf"),
  join(destino, "assets", "fonts", "Montserrat-Variable.ttf"),
);

// 3. Logos con nombres genéricos (las escenas siempre usan assets/marca/logo-*.png)
mkdirSync(join(destino, "assets", "marca"), { recursive: true });
for (const [generico, archivo] of Object.entries(marca.logos)) {
  cpSync(join(RAIZ, "marca", "logos", marcaId, archivo), join(destino, "assets", "marca", generico));
}

// 4. Metadatos y textos alternativos
const meta = { id, name: id, marca: marcaId, plantilla: plantillaId, createdAt: new Date().toISOString() };
writeFileSync(join(destino, "meta.json"), JSON.stringify(meta, null, 2) + "\n");
const pkgRuta = join(destino, "package.json");
const pkg = JSON.parse(readFileSync(pkgRuta, "utf8"));
pkg.name = id;
writeFileSync(pkgRuta, JSON.stringify(pkg, null, 2) + "\n");
for (const f of readdirSync(join(destino, "compositions"))) {
  if (!f.endsWith(".html")) continue;
  const ruta = join(destino, "compositions", f);
  writeFileSync(ruta, readFileSync(ruta, "utf8").replaceAll('alt="CGB Academy"', `alt="${marca.nombre}"`));
}

if (plantillaId === "grabacion") {
  console.log(`✓ Video creado: videos/${id}  (marca ${marca.nombre}, edición de grabación)
  1. npm run grabacion -- analizar videos/${id} <toma1.mp4> [...]
  2. Elige los tramos en videos/${id}/cortes.json
  3. npm run grabacion -- montar videos/${id}`);
  process.exit(0);
}

console.log(`✓ Video creado: videos/${id}  (marca ${marca.nombre}, plantilla ${plantillaId})

Siguientes pasos:
  1. Escribe el guion en   videos/${id}/guion/voz.txt
  2. Genera la voz:        npm run voz -- videos/${id} videos/${id}/guion/voz.txt --motor elevenlabs
  3. Ajusta escenas y data-duration en index.html según la duración de la voz
  4. Esta plantilla básica no incluye brief.json. Para el flujo completo usa npm run idea desde el inicio.
  5. Sigue AGENTS.md para revisar capturas y masterizar la exportación local.`);
