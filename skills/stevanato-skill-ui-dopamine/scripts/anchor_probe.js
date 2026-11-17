/* Prova de ancora: nenhum controle muda de X, Y ou Z entre 2 fotos da mesma tela. Mede centro, tamanho de layout (width/height
computados, fracionarios) e transform (matriz, scale e rotate); so escala pura de 0.95 a 1 passa, translate vale como moveu.
Uso: injete este arquivo -> __ancora.foto() -> exercite a tela (hover, clique, carga, erro) -> __ancora.confere(); amostra a cada 16 ms entre os dois.
Use data-ancora="nome" em controle cujo rotulo muda. confere() devolve { resumo: "ancora: N controles | FALHA k", achados: [...] };
k = moveu + redimensionou + transformou + coberto + sumiu (foto vazia, sem foto e viewport mudou contam 1). */
(function () {
  const SEL = 'button, [role="button"], a[href], input:not([type="hidden"]), select, textarea, summary, [role="tab"], [role="menuitem"], [role="switch"], [role="checkbox"], [role="radio"], [role="option"], [role="link"], [role="combobox"], [data-ancora]';
  const MODAL = 'dialog[open], [aria-modal="true"], [role="dialog"], [role="menu"], [role="listbox"]';
  const arred = (v) => Math.round(v * 10) / 10;
  const mag = (a, b) => Math.max(Math.abs(a), Math.abs(b));
  let base = null, timer = 0;

  function* achar(raiz, sel) {
    yield* raiz.querySelectorAll(sel);
    for (const h of raiz.querySelectorAll("*")) if (h.shadowRoot) yield* achar(h.shadowRoot, sel);
  }

  // motivo: offsetWidth arredonda para inteiro e 0.2 px de largura fracionaria virava dw=1; content-box soma padding e borda
  function tam(cs, dim, extras) {
    const v = parseFloat(cs[dim]);
    return Number.isNaN(v) ? null : cs.boxSizing === "border-box" ? v : v + extras.reduce((s, k) => s + (parseFloat(cs[k]) || 0), 0);
  }

  // motivo: so a/b/c/d da matriz contam; translate ja aparece como moveu e centrar com translate(-50%) e legitimo
  function transformado(cs) {
    const esc = (s) => s >= 0.949 && s <= 1.001;
    const t = cs.transform, sc = cs.scale || "none", ro = cs.rotate || "none";
    const v = t === "none" ? [1, 0, 0, 1, 0, 0] : t.slice(t.indexOf("(") + 1, -1).split(",").map(Number);
    const [a, b, c, d] = v.length === 6 ? v : [v[0], v[1], v[4], v[5]];
    const ok = esc(a) && esc(d) && Math.abs(b) < 0.001 && Math.abs(c) < 0.001 &&
      (sc === "none" || sc.split(" ").every((x) => esc(Number(x)))) && (ro === "none" || parseFloat(ro) === 0);
    return ok ? "" : [t, sc !== "none" ? "scale " + sc : "", ro !== "none" ? "rotate " + ro : ""].filter((x) => x && x !== "none").join(" ");
  }

  function medir(el) {
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    return {
      r, cx: r.x + r.width / 2, cy: r.y + r.height / 2, tf: transformado(cs),
      w: tam(cs, "width", ["paddingLeft", "paddingRight", "borderLeftWidth", "borderRightWidth"]) ?? el.offsetWidth ?? r.width,
      h: tam(cs, "height", ["paddingTop", "paddingBottom", "borderTopWidth", "borderBottomWidth"]) ?? el.offsetHeight ?? r.height,
    };
  }

  function coberto(el, r) {
    const cx = r.x + r.width / 2, cy = r.y + r.height / 2;
    if (!(cx >= 0 && cy >= 0 && cx < window.innerWidth && cy < window.innerHeight)) return null;
    const raiz = el.getRootNode();
    const t = (raiz.elementFromPoint ? raiz : document).elementFromPoint(cx, cy);
    return t && t !== el && !el.contains(t) ? t : null;
  }

  function lista() {
    const usos = {};
    const itens = [];
    for (const el of achar(document, SEL)) {
      const m = medir(el);
      if (m.r.width < 4 || m.r.height < 4) continue;
      let chave = el.dataset.ancora || el.id || el.getAttribute("data-testid") ||
        el.tagName.toLowerCase() + ":" + (el.getAttribute("aria-label") || el.textContent || el.name || el.type || "").trim().slice(0, 32);
      usos[chave] = (usos[chave] || 0) + 1;
      if (usos[chave] > 1) chave += "#" + usos[chave];
      itens.push({ el, chave, x: m.r.x, y: m.r.y, cx: m.cx, cy: m.cy, w: m.w, h: m.h, cob: !!coberto(el, m.r), px: 0, py: 0, pw: 0, ph: 0, tf: "" });
    }
    return itens;
  }

  const rolaveis = () => [...achar(document, "*")]
    .filter((e) => e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1)
    .filter((e) => /auto|scroll|overlay/.test(getComputedStyle(e).overflowX + getComputedStyle(e).overflowY))
    .map((e) => [e, e.scrollLeft, e.scrollTop]);

  // motivo: a rolagem do operador desloca todo controle, e medir durante ela acusaria tela certa
  const parado = () => scrollX === base.sx && scrollY === base.sy && base.rola.every(([e, l, t]) => !e.isConnected || (e.scrollLeft === l && e.scrollTop === t));

  function amostra() {
    if (!base || !parado()) return;
    for (const it of base.itens) {
      if (!it.el.isConnected) continue;
      const m = medir(it.el);
      if (mag(m.cx - it.cx, m.cy - it.cy) > mag(it.px, it.py)) { it.px = m.cx - it.cx; it.py = m.cy - it.cy; }
      if (mag(m.w - it.w, m.h - it.h) > mag(it.pw, it.ph)) { it.pw = m.w - it.w; it.ph = m.h - it.h; }
      if (m.tf && !it.tf) it.tf = m.tf;
    }
  }

  function foto() {
    clearInterval(timer);
    base = { itens: lista(), sx: window.scrollX, sy: window.scrollY, w: window.innerWidth, h: window.innerHeight, rola: rolaveis() };
    if (!base.itens.length) return "ancora: foto vazia";
    timer = setInterval(amostra, 16);
    return "ancora: foto de " + base.itens.length + " controles";
  }

  function confere() {
    clearInterval(timer);
    if (!base) return { resumo: "ancora: sem foto | FALHA 1", achados: ["sem foto"] };
    if (window.innerWidth !== base.w || window.innerHeight !== base.h) return { resumo: "ancora: viewport mudou, refaca a foto | FALHA 1", achados: ["viewport mudou"] };
    if (!base.itens.length) return { resumo: "ancora: 0 controles | FALHA 1", achados: ["foto vazia: tire a foto com a tela carregada"] };
    // motivo: html com scroll-behavior suave adiaria o retorno e mediria a tela em movimento
    window.scrollTo({ left: base.sx, top: base.sy, behavior: "instant" });
    for (const [e, l, t] of base.rola) if (e.isConnected) e.scrollTo({ left: l, top: t, behavior: "instant" });
    const atuais = lista();
    const achados = [];
    for (const it of base.itens) {
      let el = it.el;
      let m;
      if (el.isConnected) {
        m = medir(el);
      } else {
        const a = atuais.find((x) => x.chave === it.chave) || atuais.find((x) => Math.abs(x.x - it.x) <= 0.5 && Math.abs(x.y - it.y) <= 0.5);
        if (!a) {
          achados.push("sumiu " + it.chave);
          continue;
        }
        el = a.el;
        m = medir(el);
      }
      const fim = [m.cx - it.cx, m.cy - it.cy];
      const pico = mag(it.px, it.py) > mag(...fim);
      const [dx, dy] = pico ? [it.px, it.py] : fim;
      if (mag(dx, dy) > 0.5) achados.push("moveu " + it.chave + " dx=" + arred(dx) + " dy=" + arred(dy) + (pico ? " (pico)" : ""));
      const fimT = [m.w - it.w, m.h - it.h];
      const picoT = mag(it.pw, it.ph) > mag(...fimT);
      const [dw, dh] = picoT ? [it.pw, it.ph] : fimT;
      if (mag(dw, dh) > 0.5) achados.push("redimensionou " + it.chave + " dw=" + arred(dw) + " dh=" + arred(dh) + (picoT ? " (pico)" : ""));
      const tf = m.tf || it.tf;
      if (tf) achados.push("transformou " + it.chave + " " + tf + (m.tf ? "" : " (pico)"));
      const topo = it.cob ? null : coberto(el, m.r);
      if (topo && !topo.closest(MODAL)) achados.push("coberto " + it.chave + " por " + topo.tagName.toLowerCase());
    }
    const iframes = [...achar(document, "iframe")].length;
    return { resumo: "ancora: " + base.itens.length + " controles | FALHA " + achados.length + (iframes ? " | iframes fora da medida: " + iframes : ""), achados };
  }

  window.__ancora = { foto, confere };
})();
