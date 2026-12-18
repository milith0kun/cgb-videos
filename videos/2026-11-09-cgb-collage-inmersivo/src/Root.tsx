import React from "react";
import { Composition } from "remotion";
import { Collage, DURACION, FPS } from "./Collage";

/* Cada vídeo es una composición. Vertical 1080x1920; para horizontal, width 1920 y height 1080
   (y entonces cambia W y H en src/motor/collage.tsx). */
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Collage" component={Collage} durationInFrames={DURACION} fps={FPS} width={1080} height={1920} />
  </>
);
