const ALVO = "Click me", FRAME_W = 800;
const k = FRAME_W / innerWidth, norm = s => (s || "").replace(/\s+/g, " ").trim().toLowerCase(), alvo = norm(ALVO), out = [];
const PULAR = new Set(["SCRIPT", "STYLE", "NOSCRIPT", "TEMPLATE", "HEAD", "IFRAME", "FRAME"]);
const visivel = e => !!e.checkVisibility?.({ checkOpacity: true, checkVisibilityCSS: true }) && e.getBoundingClientRect().width > 0;
const textoDe = e => norm(e.innerText || e.value || e.getAttribute("aria-label") || e.getAttribute("placeholder") || e.title);
function varrer(raiz, ox, oy, via) {
  let porSeletor = []; try { porSeletor = [...raiz.querySelectorAll(ALVO)]; } catch {}
  const todos = [...raiz.querySelectorAll("*")];
  const porTexto = porSeletor.length ? [] : todos.filter(e => !PULAR.has(e.tagName) && !e.shadowRoot && textoDe(e).includes(alvo) && ![...e.children].some(c => textoDe(c).includes(alvo)));
  for (const e of [...porSeletor, ...porTexto]) {
    const r = e.getBoundingClientRect();
    out.push({ via, tag: e.tagName.toLowerCase(), texto: textoDe(e).slice(0, 60), visivel: visivel(e),
      desabilitado: !!e.disabled, x: Math.round((ox + r.x + r.width / 2) * k), y: Math.round((oy + r.y + r.height / 2) * k) });
  }
  for (const e of todos) {
    if (e.shadowRoot) varrer(e.shadowRoot, ox, oy, via + ">shadow:" + e.tagName.toLowerCase());
    if (e.tagName === "IFRAME" || e.tagName === "FRAME") { const r = e.getBoundingClientRect(); try { varrer(e.contentDocument, ox + r.x + e.clientLeft, oy + r.y + e.clientTop, via + ">" + e.tagName.toLowerCase()); } catch { out.push({ via, iframeOutraOrigem: e.src.slice(0, 80) }); } }
  }
}
varrer(document, 0, 0, "doc");
out.sort((a, b) => (b.visivel ?? 0) - (a.visivel ?? 0)).slice(0, 10)
