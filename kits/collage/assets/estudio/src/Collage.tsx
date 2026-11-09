import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { COLOR, Linea, Antetitulo, Textura, useFuentes } from "./motor/collage";

/* Composición de arranque. Abre la vista previa y verás este cartel con la textura del estilo.
   Aquí es donde Claude escribe las escenas de tu vídeo siguiendo ejemplo/Ejemplo.tsx:
   una función de cámara y un <Mundo> por escena, transiciones con <Iris> o barrido(), textos y <Textura>. */
export const FPS = 60;
export const DURACION = 4 * FPS;

export const Collage: React.FC = () => {
  useFuentes();
  const t = useCurrentFrame() / FPS;
  return (
    <AbsoluteFill style={{ background: `radial-gradient(80% 60% at 50% 45%, #3A2A1C 0%, ${COLOR.noche} 100%)` }}>
      <div style={{ position: "absolute", left: 92, top: 300, width: 900 }}>
        <Antetitulo t={t} at={0.3} txt="Tu estudio" />
        <Linea t={t} at={0.5} tam={120} trozos={[{ txt: "Listo para" }]} />
        <Linea t={t} at={0.75} tam={120} trozos={[{ txt: "animar.", serif: true, color: COLOR.lima }]} />
      </div>
      <Textura t={t} />
    </AbsoluteFill>
  );
};
