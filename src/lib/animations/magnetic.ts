import gsap from 'gsap';

export function magnetic(btn) {
const onMove = (e) => {
  const { left, top, width, height } = btn.getBoundingClientRect();
  const dx = e.clientX - (left - gsap.getProperty(btn, 'x') + width / 2);
  const dy = e.clientY - (top - gsap.getProperty(btn, 'y') + height / 2);
  const dist = Math.hypot(dx, dy);

  if (dist < 120) {
	const pull = (120 - dist) / 120;
	gsap.to(btn, { x: dx * pull * 0.4, y: dy * pull * 0.4, duration: 0.3, overwrite: 'auto' });
  } else {
	gsap.to(btn, { x: 0, y: 0, duration: 0.5, ease: 'elastic.out(1, 0.3)', overwrite: 'auto' });
  }
};

window.addEventListener('mousemove', onMove);
return { destroy: () => window.removeEventListener('mousemove', onMove) };
};
