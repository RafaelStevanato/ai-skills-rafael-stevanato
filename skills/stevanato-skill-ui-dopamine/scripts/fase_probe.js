/* Prova de fases: o botao conta a acao em sequencia (espera, carga, feito, assenta, nega) sem mover o retangulo e sem peca que salta.
Uso: injete este arquivo -> __fase.grava('<seletor das superficies>') -> exercite a tela (1 ciclo de cada acao, cancelar, erro, recusa, clique seguido)
-> espere tudo voltar ao repouso -> __fase.confere(). Regra: fases.md; limiares nas constantes abaixo.
confere() devolve { resumo: "fase: N botoes | FALHA k | REVISE r", achados: ["FALHA <quem> <regra>: <medida>", ...] }.
Regras: ordem | barra | cadencia | retangulo | salto | peca surgiu inteira | peca sumiu inteira | busy | disabled | surgiu | sumiu | troca com salto | repouso | clique sem fase (REVISE). Sem fase vista: FALHA 1.
retangulo: o repouso de uma fase e a ultima medida do botao antes dela (amostra por quadro); empurrao de conteudo de fora em repouso e assunto do anchor_probe, nao da fase. Escala pura de 0,95 a 1 passa so no quadro em que o botao casa :active; fora dele, escala diferente de 1 e retangulo mudado.
peca surgiu/sumiu inteira: descendente do botao que passa a ser desenhado (display) com opacity efetiva dentro do botao de 0,9 ou mais, ou que deixa de ser desenhado com a ultima amostra em 0,9 ou mais;
entrada por @starting-style e saida com allow-discrete (opacity baixa) passam.
disabled: qualquer quadro de botao gravado com o atributo disabled (padrao disabled={ocupado}) e FALHA, mesmo que volte antes do confere(); use aria-disabled="true".
repouso: so animacao viva conta (playState running ou paused; a infinita pausada segue acusada); a terminada com forwards (brilho de hover de 1 volta) passa. Animacao com alvo no proprio botao passa (halo) so sem pseudo-elemento; animacao em ::before ou ::after do botao em repouso e achado.
troca: vigia que some e outro que surge no mesmo quadro (ou no seguinte), retangulos cobrindo 50% do menor, e troca no lugar: nao acusa surgiu nem sumiu; acusa troca com salto se a opacidade efetiva pula mais de 0,5. */
(function () {
  const ORDEM = {
    parado: ["espera", "carga", "nega"], espera: ["carga", "parado", "erro"], carga: ["feito", "erro", "espera"],
    feito: ["assenta"], erro: ["assenta", "carga", "espera"], assenta: ["parado", "espera", "carga"], nega: ["parado", "espera", "carga"],
  };
  // motivo: so o fim pelo caminho natural conta cadencia; carga ou espera depois de erro, assenta ou nega e corte por clique novo
  const NATURAL = { carga: ["feito", "erro", "espera"], feito: ["assenta"], erro: ["assenta"], assenta: ["parado"], nega: ["parado"] };
  // motivo: a prova roda isolada. fase_probe.test.html confere os limites com assets/fases/fases.js, descontada a tolerancia de amostragem.
  const MIN = { carga: [950, 950], feito: [950, 950], erro: [1750, 1750], assenta: [550, 550], nega: [300, 300] }; // [normal, curta] em ms
  const TOL_RETANGULO = 0.5, TOL_SALTO = 0.5, TOL_TROCA = 0.5, COBRE_TROCA = 0.5, OPACO = 0.9, VISIVEL = 0.01;
  const QUADRO_MAX_MS = 40, POS_REPOUSO_MS = 700, CLIQUE_MS = 150, MAX_DISABLED = 10;
  const BOTOES = 'button, [role="button"], .fase, [data-fase]';
  let g = null;

  const agora = () => performance.now();
  const arred = (v) => Math.round(v * 100) / 100;
  const faseDe = (el) => el.getAttribute("data-fase") || "parado";
  const vazia = (c) => !(c.w > 0 || c.h > 0);
  const desc = (n) => n.tagName.toLowerCase() + (n.id ? "#" + n.id : n.classList && n.classList[0] ? "." + n.classList[0] : "");

  function nome(el, rotulo) {
    const d = el.dataset && (el.dataset.ancora || el.dataset.acao);
    if (d || el.id) return d || el.id;
    return (rotulo && (el.getAttribute("aria-label") || el.textContent || "").trim().replace(/\s+/g, " ").slice(0, 32)) || desc(el);
  }

  // motivo: width e height computados sao o layout (getBoundingClientRect inclui a escala de compressao do :active, que nao e fase)
  function tam(cs, dim, extras) {
    const v = parseFloat(cs[dim]);
    return Number.isNaN(v) ? null : cs.boxSizing === "border-box" ? v : v + extras.reduce((s, k) => s + (parseFloat(cs[k]) || 0), 0);
  }

  // motivo: escala pura de 0.95 a 1 so passa no quadro :active (compressao tatil); fora dele, translate, rotate e escala diferente de 1 movem ou deformam o botao
  function transformado(cs, ativo) {
    const esc = (v) => (ativo ? v >= 0.949 : v >= 0.999) && v <= 1.001;
    const t = cs.transform, sc = cs.scale || "none", ro = cs.rotate || "none", tr = cs.translate || "none";
    const v = t === "none" ? [1, 0, 0, 1, 0, 0] : t.slice(t.indexOf("(") + 1, -1).split(",").map(Number);
    const [a, b, c, d] = v.length === 6 ? v : [v[0], v[1], v[4], v[5]];
    const ok = esc(a) && esc(d) && Math.abs(b) < 0.001 && Math.abs(c) < 0.001 && (sc === "none" || sc.split(" ").every((x) => esc(Number(x)))) && (ro === "none" || parseFloat(ro) === 0) && (tr === "none" || parseFloat(tr) === 0);
    return ok ? "" : [t, sc !== "none" ? "scale " + sc : "", ro !== "none" ? "rotate " + ro : "", tr !== "none" ? "translate " + tr : ""].filter((x) => x && x !== "none").join(" ");
  }

  // retangulo = centro em coordenada de documento (a rolagem da pagina nao conta) + tamanho de layout + transform fora da compressao
  function caixa(el) {
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    const volta = cs.transform !== "none" && el.getAnimations().some((a) =>
      a.transitionProperty === "transform" && a.effect.getTiming().duration <= 200 &&
      ["none", "scale(1)", "matrix(1, 0, 0, 1, 0, 0)"].includes(a.effect.getKeyframes().at(-1).transform));
    return {
      cx: r.x + r.width / 2 + window.scrollX, cy: r.y + r.height / 2 + window.scrollY, tf: transformado(cs, el.matches(":active") || volta),
      w: tam(cs, "width", ["paddingLeft", "paddingRight", "borderLeftWidth", "borderRightWidth"]) ?? r.width,
      h: tam(cs, "height", ["paddingTop", "paddingBottom", "borderTopWidth", "borderBottomWidth"]) ?? r.height,
    };
  }

  // motivo: botao escondido no repouso mede 0x0; a 1a medida nao vazia vira o repouso dele
  function foto(el) {
    let b = g.base.get(el);
    if (!b) g.base.set(el, (b = { c: null, quem: nome(el, true) }));
    if (!b.c) {
      const c = caixa(el);
      if (!vazia(c)) b.c = c;
    }
    return b;
  }

  // motivo: mesmo defeito em varios quadros vira 1 linha; com medida, fica a maior
  function acha(nivel, quem, regra, texto, mag) {
    const k = nivel + "|" + quem + "|" + regra + "|" + (mag === undefined ? texto : "");
    const o = g.ach.get(k);
    if (!o || (mag !== undefined && mag > o.mag)) g.ach.set(k, { nivel, linha: nivel + " " + quem + " " + regra + ": " + texto, mag });
  }

  function abre(el, fase) {
    const r = { el, quem: foto(el).quem, fase, t: null, ate: fase === "parado" ? 0 : Infinity, pecas: null, pt: 0 };
    g.recs.set(el, r);
    return r;
  }

  function troca(r, para, t) {
    const de = r.fase;
    const prox = ORDEM[de];
    if (!ORDEM[para]) acha("FALHA", r.quem, "ordem", 'fase desconhecida "' + para + '"');
    else if (prox && !prox.includes(para)) {
      acha("FALHA", r.quem, "ordem", de + " -> " + para + " (de " + de + " so vai a " + prox.join(", ") + ")");
    }
    const natural = (NATURAL[de] || []).includes(para);
    const min = MIN[de];
    if (natural && min && r.t !== null) {
      const lim = min[r.el.dataset.ritmo === "curta" ? 1 : 0], dt = t - r.t;
      if (dt < lim) acha("FALHA", r.quem, "cadencia", de + " -> " + para + " em " + Math.round(dt) + " ms (minimo " + lim + ")");
    }
    if (de === "carga" && para === "feito" && !r.cheia) acha("FALHA", r.quem, "barra", "confirmacao antes de um quadro com a barra cheia");
    if (para === "carga") r.cheia = false;
    r.fase = para;
    r.t = t;
    r.ate = para === "parado" ? t + POS_REPOUSO_MS : Infinity;
  }

  function processa(lote) {
    if (!g) return;
    const t = agora(), porEl = new Map();
    for (const m of lote) if (m.type === "attributes") (porEl.get(m.target) || porEl.set(m.target, []).get(m.target)).push(m);
    // botao que monta ja em fase conta como montado em fase: sem cadencia da 1a fase
    for (const m of lote) {
      for (const n of m.addedNodes || []) {
        if (n.nodeType !== 1) continue;
        for (const el of [n, ...n.querySelectorAll(BOTOES)]) {
          if (!el.matches(BOTOES)) continue;
          foto(el);
          if (el.hasAttribute("data-fase") && !porEl.has(el) && !g.recs.has(el)) {
            const r = abre(el, faseDe(el));
            if (r.fase !== "parado") g.ganhos.push({ el, quem: r.quem, t });
          }
        }
      }
    }
    for (const [el, ms] of porEl) {
      let r = g.recs.get(el);
      if (!r) r = abre(el, ms[0].oldValue || "parado");
      ms.forEach((m, i) => {
        const para = i + 1 < ms.length ? ms[i + 1].oldValue || "parado" : faseDe(el);
        if (para === r.fase) return;
        troca(r, para, t);
        if (para !== "parado") g.ganhos.push({ el, quem: r.quem, t });
      });
    }
  }

  // peca desenhada = descendente (e pseudo-elemento de descendente ou do proprio botao) com caixa; so estas contam salto
  // cada peca guarda [opacity propria, opacity efetiva dentro do botao]; vazio = botao nao desenhado
  function pecas(btn) {
    const mapa = new Map();
    if (!btn.getClientRects().length) return mapa;
    [btn, ...btn.querySelectorAll("*")].forEach((n, i) => {
      if (!n.getClientRects().length) return;
      const o = {}, cs = getComputedStyle(n);
      let dentro = 1;
      for (let a = n.parentElement; n !== btn && a !== btn; a = a.parentElement) dentro *= parseFloat(getComputedStyle(a).opacity);
      if (i && cs.visibility !== "hidden") o[""] = [parseFloat(cs.opacity), dentro * parseFloat(cs.opacity)];
      for (const p of ["::before", "::after"]) {
        const ps = getComputedStyle(n, p);
        if (ps.content !== "none" && ps.content !== "normal" && ps.display !== "none" && ps.visibility !== "hidden") o[p] = [parseFloat(ps.opacity), (i ? dentro * parseFloat(cs.opacity) : 1) * parseFloat(ps.opacity)];
      }
      mapa.set(n, o);
    });
    return mapa;
  }

  const sem = (n, k) => desc(n) + k;
  function salto(r, t) {
    const cur = pecas(r.el);
    // motivo: quadro longo (aba em segundo plano, carga pesada) avanca a animacao sem ser salto de 1 quadro
    if (cur.size && r.pecas && t - r.pt <= QUADRO_MAX_MS) {
      for (const [n, o] of cur) {
        const p = r.pecas.get(n) || {};
        for (const k in o) {
          if (!(k in p)) { if (o[k][1] >= OPACO) acha("FALHA", r.quem, "peca surgiu inteira", sem(n, k) + " passou a ser desenhado com opacity efetiva " + arred(o[k][1]) + " (de 0 a " + OPACO + " tem de subir)", o[k][1]); continue; }
          const d = Math.abs(o[k][0] - p[k][0]);
          if (d > TOL_SALTO) acha("FALHA", r.quem, "salto", "opacity de " + sem(n, k) + " " + arred(p[k][0]) + " -> " + arred(o[k][0]) + " em " + Math.round(t - r.pt) + " ms (fase " + r.fase + ")", d);
        }
      }
      // peca que deixou de ser desenhada (display, remocao ou visibility): a ultima amostra tem de ter baixado
      for (const [n, p] of r.pecas) {
        const o = cur.get(n) || {};
        for (const k in p) if (!(k in o) && p[k][1] >= OPACO) acha("FALHA", r.quem, "peca sumiu inteira", sem(n, k) + " deixou de ser desenhado com a ultima amostra em opacity efetiva " + arred(p[k][1]) + " (tem de baixar antes)", p[k][1]);
      }
    }
    r.pecas = cur.size ? cur : null;
    r.pt = t;
  }

  // opacidade efetiva = produto da opacity do elemento e dos ancestrais; -1 se nao desenhado
  function efetiva(el) {
    if (!el.isConnected || !el.getClientRects().length || getComputedStyle(el).visibility === "hidden") return -1;
    let o = 1;
    for (let n = el; n; n = n.parentElement) o *= parseFloat(getComputedStyle(n).opacity);
    return o;
  }

  const area = (el) => { const r = el.getBoundingClientRect(); return { x: r.x + window.scrollX, y: r.y + window.scrollY, w: r.width, h: r.height }; };
  function cobre(a, b) {
    const w = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), h = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y), menor = Math.min(a.w * a.h, b.w * b.h);
    return w > 0 && h > 0 && menor > 0 && w * h >= COBRE_TROCA * menor;
  }
  const sumiu = (s) => { if (s.o >= OPACO) acha("FALHA", s.v.quem, "sumiu", "sumiu inteiro: ultima amostra com opacidade efetiva " + arred(s.o) + " (tem de baixar antes)"); };

  // motivo: o que sai espera 1 quadro por quem entra no seguinte; par que se cobre e troca no lugar (continuidade), nao surgiu nem sumiu
  function vigias() {
    if (!g.sel) return;
    for (const el of document.querySelectorAll(g.sel)) if (!g.vig.has(el)) g.vig.set(el, { quem: nome(el), vis: false, ult: 0, r: null });
    const saiu = [], entrou = [];
    for (const [el, v] of g.vig) {
      const o = efetiva(el), vis = o >= VISIVEL, r = vis ? area(el) : null;
      if (vis && !v.vis) entrou.push({ v, o, r });
      if (!vis && v.vis) saiu.push({ v, o: v.ult, r: v.r, velho: false });
      v.vis = vis;
      if (vis) { v.ult = o; v.r = r; }
      if (!vis && !el.isConnected) g.vig.delete(el);
    }
    const fila = g.pend.concat(saiu);
    g.pend = [];
    for (const e of entrou) {
      const i = fila.findIndex((s) => s.r && cobre(s.r, e.r));
      if (i < 0) {
        if (e.o >= OPACO) acha("FALHA", e.v.quem, "surgiu", "surgiu inteiro: 1a amostra com opacidade efetiva " + arred(e.o) + " (de 0 a " + OPACO + " tem de subir)");
        continue;
      }
      const s = fila.splice(i, 1)[0], d = Math.abs(e.o - s.o);
      if (d > TOL_TROCA) acha("FALHA", e.v.quem, "troca com salto", "saiu " + s.v.quem + " com opacidade efetiva " + arred(s.o) + " e entrou com " + arred(e.o) + " (diferenca maxima " + TOL_TROCA + ")", d);
    }
    for (const s of fila) {
      if (s.velho) sumiu(s);
      else { s.velho = true; g.pend.push(s); }
    }
  }

  // motivo: o repouso e a ultima medida antes da fase; botao em fase ou nos POS_REPOUSO_MS depois dela fica congelado, o resto segue o layout
  function repouso(t) {
    for (const el of document.querySelectorAll(BOTOES)) {
      const b = foto(el), r = g.recs.get(el);
      if (r && (r.fase !== "parado" || t <= r.ate)) continue;
      const c = caixa(el);
      if (!vazia(c)) b.c = c;
    }
  }

  function quadro() {
    if (!g) return;
    const t = agora();
    repouso(t);
    for (const r of g.recs.values()) {
      if (t > r.ate || !r.el.isConnected) continue;
      const b = foto(r.el), c = caixa(r.el);
      if (b.c && !vazia(c)) {
        const dx = c.cx - b.c.cx, dy = c.cy - b.c.cy, dw = c.w - b.c.w, dh = c.h - b.c.h, d = Math.max(Math.abs(dx), Math.abs(dy), Math.abs(dw), Math.abs(dh));
        if (d > TOL_RETANGULO || c.tf) {
          acha("FALHA", r.quem, "retangulo",
            "dx=" + arred(dx) + " dy=" + arred(dy) + " dw=" + arred(dw) + " dh=" + arred(dh)
            + (c.tf ? " transform " + c.tf : "") + (r.fase === "parado" ? " depois do repouso" : " na fase " + r.fase) + " (repouso centro " + arred(b.c.cx) + "," + arred(b.c.cy) + " " + arred(b.c.w) + "x" + arred(b.c.h) + ")", d + (c.tf ? 1000 : 0));
        }
      }
      if (r.fase === "carga" && r.el.getAttribute("aria-busy") !== "true") acha("FALHA", r.quem, "busy", 'fase carga sem aria-busy="true"');
      if (r.fase === "carga" && r.el.hasAttribute("data-completa")) {
        const barra = r.el.querySelector(".fase-trilho");
        if (!barra) r.cheia = !r.el.classList.contains("fase");
        else {
          const faixa = barra.getBoundingClientRect(), alvo = r.el.getBoundingClientRect();
          r.cheia = faixa.width > 0 && Math.abs(faixa.height - r.el.clientHeight) < 1 && getComputedStyle(barra).opacity === "1"
            && Math.abs(faixa.right - alvo.right + r.el.clientLeft) < 1 && Math.abs(faixa.left - alvo.left - r.el.clientLeft) < 1;
        }
      }
      // motivo: disabled={ocupado} volta ao normal antes do confere(); so a amostra por quadro pega
      if (r.el.matches("[disabled]") || r.el.querySelector("button[disabled]")) acha("FALHA", r.quem, "disabled", "atributo disabled na fase " + r.fase + " (use aria-disabled=\"true\" e title com o motivo)", 1);
      salto(r, t);
    }
    vigias();
    g.raf = requestAnimationFrame(quadro);
  }

  function clique(e) {
    const el = e.target.closest && e.target.closest('button, [role="button"]');
    if (!el) return;
    const dono = el.closest("[data-fase]");
    if (dono && faseDe(dono) !== "parado") return; // em curso: o botao ignora o clique de proposito
    g.cliques.push({ el, quem: nome(el, true), t: agora() });
  }

  function para() {
    if (!g) return;
    g.obs.disconnect();
    cancelAnimationFrame(g.raf);
    document.removeEventListener("click", g.clique, true);
  }

  function grava(sel) {
    para();
    g = { sel: sel || "", recs: new Map(), base: new WeakMap(), vig: new Map(), pend: [], ach: new Map(), ganhos: [], cliques: [], clique };
    for (const el of document.querySelectorAll(BOTOES)) foto(el);
    for (const el of document.querySelectorAll("[data-fase]")) abre(el, faseDe(el));
    if (g.sel) for (const el of document.querySelectorAll(g.sel)) { const o = efetiva(el); g.vig.set(el, { quem: nome(el), vis: o >= VISIVEL, ult: Math.max(o, 0), r: o >= VISIVEL ? area(el) : null }); }
    g.obs = new MutationObserver(processa);
    g.obs.observe(document, { subtree: true, childList: true, attributes: true, attributeFilter: ["data-fase"], attributeOldValue: true });
    document.addEventListener("click", clique, true);
    g.raf = requestAnimationFrame(quadro);
    return "fase: gravando " + g.recs.size + " botoes ja em fase";
  }

  // motivo: botao que remonta (troca de tela, key nova) e o mesmo botao; conta 1 por nome
  const quantos = () => new Set([...g.recs.values()].map((r) => r.quem)).size;

  function confere() {
    if (!g) return { resumo: "fase: sem gravacao | FALHA 1", achados: ["FALHA tela gravacao: chame __fase.grava() antes"] };
    processa(g.obs.takeRecords());
    para();
    const t = agora();
    for (const s of g.pend) sumiu(s);
    if (!g.recs.size) return { resumo: "fase: 0 botoes | FALHA 1", achados: ["FALHA tela fases: nenhuma fase vista entre grava e confere"] };

    for (const r of g.recs.values()) {
      if (r.el.isConnected && r.fase !== "parado") acha("REVISE", r.quem, "repouso", 'fase "' + r.fase + '" ainda aberta no confere: a regra de repouso nao foi medida');
    }
    [...document.querySelectorAll("button[disabled]")].slice(0, MAX_DISABLED).forEach((b) => acha("FALHA", nome(b, true), "disabled", "button[disabled] nativo (use aria-disabled=\"true\" e title com o motivo)", 1));

    if (!document.querySelector("[data-fase]")) {
      for (const an of document.getAnimations()) {
        const alvo = an.effect && an.effect.target;
        // motivo: animacao terminada com fill forwards segue em getAnimations() mas nao se move; so running ou paused e achado
        if (!alvo || (an.playState !== "running" && an.playState !== "paused")) continue;
        for (const r of g.recs.values()) {
          // motivo: o halo (alvo e o proprio botao, sem pseudo-elemento) e permitido; ::before e ::after do botao nao
          if (r.el.contains(alvo) && (r.el !== alvo || an.effect.pseudoElement)) acha("FALHA", r.quem, "repouso", "animacao " + (an.animationName || an.transitionProperty || an.id || "sem nome") + " aplicada em " + desc(alvo) + (an.effect.pseudoElement || "") + " com a tela em repouso");
        }
      }
    }

    // motivo: clique de menos de 150 ms ainda nao teve tempo de ganhar fase; fica fora em vez de acusar a toa
    for (const c of g.cliques) {
      if (t - c.t < CLIQUE_MS) continue;
      const ganhou = g.ganhos.some((x) => x.t >= c.t && x.t <= c.t + CLIQUE_MS && (x.el === c.el || x.quem === c.quem || c.el.contains(x.el) || x.el.contains(c.el)));
      if (!ganhou) acha("REVISE", c.quem, "clique sem fase", "clique sem data-fase em " + CLIQUE_MS + " ms (botao de dispensa passa)");
    }

    const lista = [...g.ach.values()];
    const f = lista.filter((a) => a.nivel === "FALHA"), rv = lista.filter((a) => a.nivel === "REVISE");
    return { resumo: "fase: " + quantos() + " botoes | FALHA " + f.length + " | REVISE " + rv.length, achados: [...f, ...rv].map((a) => a.linha) };
  }

  window.__fase = { grava, confere, MIN };
})();
