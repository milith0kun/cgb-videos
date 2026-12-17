// Explicador de prueba de 15 s para CGB Capacitaciones.
const C = { navy: '#0b1d3a', gold: '#d69b27', blue: '#3c6fa8', soft: '#645e54' };

export default {
  intro(s) {
    const { top, h, w } = s.safe;
    const u = Math.min(w, h) / 100;
    s.title('CGB Capacitaciones', { y: top + h * 0.42, size: u * 12, at: -1 });
    s.line([[s.W / 2 - u * 35, top + h * 0.56], [s.W / 2 + u * 35, top + h * 0.56]], { at: '#hola', color: C.gold, width: 6 });
    s.text('Formación que transforma', { y: top + h * 0.66, size: u * 5.5, color: C.soft, at: '#hola' });
  },

  main(s) {
    const { top, h, w, left } = s.safe;
    const u = Math.min(w, h) / 100;
    const y = top + h * 0.48;
    const xs = [left + w * 0.2, left + w * 0.5, left + w * 0.8];
    s.icon('video', { x: xs[0], y, size: u * 22, color: C.blue, at: '#crea' });
    s.text('Cursos en video', { x: xs[0], y: y + u * 18, size: u * 4.8, at: '#crea' });
    s.arrow([xs[0] + u * 14, y], [xs[1] - u * 14, y], { at: '#ia', color: C.gold, width: 6 });
    s.icon('sparkles', { x: xs[1], y, size: u * 22, color: C.gold, at: '#ia' });
    s.text('Inteligencia artificial', { x: xs[1], y: y + u * 18, size: u * 4.8, at: '#ia' });
    s.arrow([xs[1] + u * 14, y], [xs[2] - u * 14, y], { at: '#rapido', color: C.gold, width: 6 });
    s.icon('rocket', { x: xs[2], y, size: u * 22, color: C.blue, at: '#rapido' });
    s.text('Más rápido', { x: xs[2], y: y + u * 18, size: u * 4.8, at: '#rapido' });
  },

  outro(s) {
    const { top, h, w } = s.safe;
    const u = Math.min(w, h) / 100;
    s.icon('graduation-cap', { y: top + h * 0.36, size: u * 24, color: C.gold, at: '#fin' });
    s.text('Aprende a tu ritmo, donde estés', { y: top + h * 0.62, size: u * 7, font: 'display', at: '#fin' });
  },
};
