const FRAME_W = 800; // width of the "coordinate frame" of the last screenshot (Claude browser pane: 800; Claude in Chrome: innerWidth)
// scroll ONCE (to the 1st selector) and measure all afterwards; measuring one, scrolling, measuring another leaves the 1st coordinate stale
const xy = async (...seletores) => {
  const els = seletores.map(s => document.querySelector(s));
  els[0].scrollIntoView({ block: "center", behavior: "instant" });
  await new Promise(r => setTimeout(r, 300));
  const k = FRAME_W / innerWidth;
  return els.map(e => {
    const r = e.getBoundingClientRect();
    return [Math.round((r.x + r.width / 2) * k), Math.round((r.y + r.height / 2) * k)];
  });
};
await xy("#origem", "#destino")  // [[x,y],[x,y]]
