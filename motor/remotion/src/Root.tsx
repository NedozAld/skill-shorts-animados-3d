import React from "react";
import { Composition } from "remotion";
import { AlexShort } from "./videos/alejandro/Alex";
import { TOTAL, FPS } from "./videos/alejandro/story";

// Registra cada short nuevo aquí, con su propio id (= nombre de la composición que pasas a `remotion render`).
// Cada video vive en src/videos/<nombre>/ y expone: el componente (Alex.tsx -> AlexShort) y story.ts (TOTAL, FPS).
export const Root: React.FC = () => (
  <>
    <Composition
      id="Alejandro"
      component={AlexShort}
      durationInFrames={TOTAL}
      fps={FPS}
      width={1080}
      height={1920}
    />
  </>
);
