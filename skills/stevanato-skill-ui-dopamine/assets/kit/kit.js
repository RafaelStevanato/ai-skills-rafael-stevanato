/* Peças do kit: preferência, sons, onda, ação, linhas, ficha, Central, folha, menu e aviso. Visual em kit.css. Regras em references/.
Licença Apache-2.0, em LICENSE-APACHE da skill. Uso completo: demo.js (app), painel.js (lista densa e formulário) e pagina.html (página longa).
Carregue no <head>, sem defer: a aparência salva entra antes da primeira pintura.
No <html>, data-chave é o nome do produto no armazenamento e data-cor é a cor inicial, lida também pelo CSS. data-sons="nao" deixa muda a página aberta a visitantes.
Kit.linha({ tipo: "chave" | "opcoes" | "lista" | "faixa" | "cores" | "acao" | "fato", chave, nome, detalhe, dica, palavras, ... }) devolve a linha viva.
A mesma definição serve à ficha e à Central: mudar uma muda a outra. Para editar um registro, passe le e grava no lugar de chave: nada vai para a preferência. travada: [chave, motivo] para chave, lista, faixa e acao: em opcoes o motivo empurraria o trilho. */
const Kit = (() => {
  "use strict";
  const raiz = document.documentElement;
  // invariante: fase_probe.test.html compara os mínimos da sonda com estes tempos
  const TEMPOS = { carga: 1000, completa: 160, feito: 1000, erro: 1800, aviso: 4000, desfazer: 8000 };
  const CORES = ["Rubi", "Cobre", "Dourado", "Oliva", "Verde", "Turquesa", "Azul", "Violeta", "Rosa", "Grafite"];
  const TRACOS = {
    baixo: "m7 10 5 5 5-5", cima: "m7 14 5-5 5 5", direita: "m10 7 5 5-5 5", volta: "M19 12H5m6-6-6 6 6 6", fecha: "M6 6l12 12M18 6 6 18",
    visto: "m5 12.5 4.5 4.5L19 7.5", busca: "M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14Zm5-2 4 4", mais: "M12 5v14M5 12h14",
    pontos: "M5.5 12h.01M12 12h.01M18.5 12h.01", alerta: "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm0-13v5m0 3h.01",
    cadeado: "M7 11V8a5 5 0 0 1 10 0v3M6 11h12v9H6z", desfaz: "M8 5 4 9l4 4M4 9h10a5 5 0 0 1 0 10h-4",
    sol: "M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm0-13v1.5M12 19.5V21M3 12h1.5M19.5 12H21M5.6 5.6l1 1M17.4 17.4l1 1M5.6 18.4l1-1M17.4 6.6l1-1",
  };

  /* ---------- base ---------- */
  function no(tag, props = {}, ...filhos) {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(props)) {
      if (v == null || (v === false && !k.startsWith("aria-"))) continue;
      if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
      else if (k === "texto") e.textContent = v;
      else e.setAttribute(k, v === true && !k.startsWith("aria-") ? "" : v);
    }
    e.append(...filhos.flat().filter((f) => f != null && f !== false));
    return e;
  }
  function icone(nome) {
    const e = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    e.setAttribute("viewBox", "0 0 24 24");
    e.setAttribute("aria-hidden", "true");
    e.innerHTML = `<path d="${TRACOS[nome] || nome}"/>`;
    if (nome === "pontos") e.style.strokeWidth = 2.4;
    return e;
  }
  const plano = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const FOCAVEL = 'button:not([tabindex="-1"]), a[href], input, [tabindex="0"]';
  const semPonteiro = () => matchMedia("(hover: none)").matches;
  const calmo = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
  let porTecla = false;
  addEventListener("keydown", () => { porTecla = true; }, true);
  addEventListener("pointerdown", () => { porTecla = false; }, true);

  /* ---------- foco: nunca cai no vazio ---------- */
  function foca(e) {
    const nome = e?.dataset?.ancora;
    (e?.isConnected ? e : (nome && document.querySelector(`[data-ancora="${CSS.escape(nome)}"]`)) || document.querySelector(".lugar:not([hidden])"))?.focus({ preventScroll: true });
  }
  // troca o conteúdo e devolve o foco ao mesmo data-ancora ou, se ele saiu, ao vizinho que ocupou o lugar
  function redesenha(caixa, ...filhos) {
    const foco = document.activeElement, i = caixa.contains(foco) ? [...caixa.querySelectorAll(FOCAVEL)].indexOf(foco) : -1;
    caixa.replaceChildren(...filhos.flat());
    if (i < 0) return;
    const todos = [...caixa.querySelectorAll(FOCAVEL)], nome = foco.dataset.ancora;
    foca(todos.find((e) => nome && e.dataset.ancora === nome) || todos[Math.min(i, todos.length - 1)]);
  }

  /* ---------- preferência: muda na hora, fica salva, e sem armazenamento vale na sessão ---------- */
  const CHAVE = raiz.dataset.chave || "kit", corInicial = CORES.find((c) => c.toLowerCase() === raiz.dataset.cor) || "Cobre";
  const valores = { tema: "Sistema", cor: corInicial, sons: raiz.dataset.sons !== "nao", animar: true, tamanho: 100 }, ouvintes = [], recentes = [];
  try { Object.assign(valores, JSON.parse(localStorage[CHAVE] || "{}")); } catch { /* motivo: armazenamento bloqueado mantém o padrão */ }
  const valor = (k) => valores[k];
  function muda(k, v) {
    valores[k] = v;
    try { localStorage[CHAVE] = JSON.stringify(valores); } catch { /* motivo: a escolha segue valendo na sessão */ }
    for (let i = ouvintes.length - 1; i >= 0; i--) {
      const o = ouvintes[i];
      if (o.dono && o.visto && !o.dono.isConnected) ouvintes.splice(i, 1);
      else if (o.k === k) o.fn(v);
    }
  }
  function ouve(k, fn, dono) {
    const o = { k, fn, dono, visto: false };
    ouvintes.push(o);
    if (dono) requestAnimationFrame(() => { o.visto = true; });
    fn(valores[k]);
  }

  /* ---------- aparência ---------- */
  const claroNoSistema = matchMedia("(prefers-color-scheme: light)");
  function veste() {
    const tema = valores.tema === "Sistema" ? (claroNoSistema.matches ? "claro" : "escuro") : valores.tema.toLowerCase();
    Object.assign(raiz.dataset, { tema, cor: valores.cor.toLowerCase() });
    raiz.style.setProperty("--tamanho", valores.tamanho / 100);
  }
  function troca() {
    if (document.startViewTransition && !calmo() && document.readyState === "complete") document.startViewTransition(veste);
    else veste();
  }
  veste();
  ["tema", "cor"].forEach((k) => ouvintes.push({ k, fn: troca }));
  ouvintes.push({ k: "tamanho", fn: veste });
  claroNoSistema.addEventListener("change", troca);

  /* ---------- sons: ré maior pentatônico, baixos e curtos. Só o mais forte de cada gesto toca ---------- */
  const FORCA = ["mover", "escolher", "desligar", "ligar", "aba", "voltar", "abrir", "confirmar", "concluir", "erro"];
  const VIDRO = [[1, 1, 1], [2, .2, .55], [2.8, .08, .3], [5.2, .03, .2]], FELTRO = [[1, 1, 1], [2, .12, .5], [3, .04, .3]];
  // cada receita: duração, pico, corte do brilho em Hz e camadas. baque(início, de, até, queda, força) | nota(início, Hz, queda, força, timbre) | sopro(início, duração, de, até, força)
  const RECEITAS = {
    mover: [.08, .06, 5000, ["baque", 0, 280, 180, .01, .7], ["nota", 0, 1175, .012, .4, FELTRO]],
    escolher: [.14, .1, 6200, ["baque", 0, 260, 150, .011, .6], ["nota", 0, 988, .022, .55, VIDRO]],
    desligar: [.2, .1, 4400, ["baque", 0, 210, 120, .012, .5], ["nota", 0, 988, .018, .4, FELTRO], ["nota", .042, 740, .03, .5, FELTRO]],
    ligar: [.21, .11, 6200, ["baque", 0, 210, 120, .012, .5], ["nota", 0, 740, .018, .4, FELTRO], ["nota", .042, 988, .038, .5, VIDRO]],
    aba: [.26, .1, 6200, ["baque", 0, 240, 140, .013, .45], ["sopro", 0, .16, 500, 2000, .65], ["nota", .03, 880, .036, .45, VIDRO]],
    voltar: [.34, .1, 5000, ["nota", 0, 880, .028, .36, VIDRO], ["nota", .05, 659, .05, .48, FELTRO], ["sopro", 0, .15, 1600, 540, .45]],
    abrir: [.54, .1, 6200, ["sopro", 0, .25, 360, 2400, .75], ["nota", .05, 587, .09, .32, VIDRO], ["nota", .1, 880, .11, .3, VIDRO]],
    confirmar: [.6, .16, 6800, ["baque", 0, 180, 90, .025, .65], ["nota", 0, 587, .09, .52, VIDRO], ["nota", .055, 880, .13, .46, VIDRO]],
    concluir: [1.1, .16, 7200, ["nota", 0, 587, .13, .46, VIDRO], ["nota", .09, 880, .16, .44, VIDRO], ["nota", .18, 1175, .22, .4, VIDRO], ["nota", .28, 1480, .2, .12, VIDRO]],
    erro: [.5, .15, 2500, ["baque", 0, 160, 80, .032, .6], ["nota", 0, 294, .06, .55, FELTRO], ["baque", .13, 160, 80, .032, .6], ["nota", .13, 277, .06, .6, FELTRO]],
  };
  const TAU = 2 * Math.PI, prontos = {};
  let audio, pedido = null, calado = false;
  function sintetiza(nome, taxa) {
    const [dura, pico, corte, ...camadas] = RECEITAS[nome], y = new Float32Array(Math.ceil(dura * taxa));
    for (const [tipo, inicio, a, b, c, d] of camadas) {
      const de = Math.round(inicio * taxa);
      let fase = 0, y1 = 0, y2 = 0, x1 = 0, x2 = 0, sorte = 7;
      for (let n = 0; de + n < y.length; n++) {
        const t = n / taxa;
        if (tipo === "baque") {
          fase += TAU * (b + (a - b) * Math.exp(-t / (c / 2))) / taxa;
          y[de + n] += d * Math.min(t / .0018, 1) * Math.sin(fase) * Math.exp(-t / c);
        } else if (tipo === "nota") {
          y[de + n] += c * Math.min(t / .003, 1) * d.reduce((s, [r, g, q]) => s + g * Math.sin(TAU * a * r * t) * Math.exp(-t / (b * q)), 0);
        } else {
          const k = t / a;
          if (k >= 1) break;
          const w = TAU * b * (c / b) ** k / taxa, alfa = Math.sin(w) / 2.2;
          sorte = (sorte * 16807) % 2147483647;
          const x = sorte / 1073741823 - 1, v = (alfa * x - alfa * x2 + 2 * Math.cos(w) * y1 - (1 - alfa) * y2) / (1 + alfa);
          x2 = x1; x1 = x; y2 = y1; y1 = v;
          y[de + n] += d * v * Math.sin(Math.PI * k) ** 2;
        }
      }
    }
    const k = 1 - Math.exp(-TAU * corte / taxa);
    let p = 0, q = 0, topo = 0;
    for (let n = 0; n < y.length; n++) { p += k * (y[n] - p); q += k * (p - q); y[n] = q * Math.min(1, (y.length - n) / (.012 * taxa)); topo = Math.max(topo, Math.abs(y[n])); }
    return y.map((v) => v * pico / topo);
  }
  function toca() {
    const nome = pedido;
    pedido = null;
    try {
      audio ||= new AudioContext();
      if (audio.state === "suspended") audio.resume();
      if (!prontos[nome]) {
        const amostras = sintetiza(nome, audio.sampleRate);
        prontos[nome] = audio.createBuffer(1, amostras.length, audio.sampleRate);
        prontos[nome].copyToChannel(amostras, 0);
      }
      const fonte = audio.createBufferSource();
      fonte.buffer = prontos[nome];
      fonte.connect(audio.destination);
      fonte.start();
    } catch { /* motivo: sem saída de áudio a interface segue muda */ }
  }
  function som(nome) {
    if (!valores.sons || calado || !navigator.userActivation?.hasBeenActive) return;
    if (pedido) { if (FORCA.indexOf(nome) > FORCA.indexOf(pedido)) pedido = nome; return; }
    pedido = nome;
    setTimeout(toca);
  }

  /* ---------- fundo vivo: duas fitas finas e poucas fagulhas no terço inferior ---------- */
  function fundo(tela) {
    const c = tela.getContext("2d"), ruido = no("canvas", { width: 96, height: 96 }), r = ruido.getContext("2d"), grao = r.createImageData(96, 96);
    for (let i = 0; i < grao.data.length; i += 4) { grao.data.fill(Math.random() * 255, i, i + 3); grao.data[i + 3] = 255; }
    r.putImageData(grao, 0, 0);
    tela.parentElement.style.setProperty("--ruido", `url(${ruido.toDataURL()})`);
    let t = 30, energia = .25, alvo = .25, antes = 0, quadro = 0;
    function pinta() {
      const w = tela.clientWidth, h = tela.clientHeight, e = Math.min(devicePixelRatio, 2);
      if (tela.width !== Math.round(w * e) || tela.height !== Math.round(h * e)) { tela.width = Math.round(w * e); tela.height = Math.round(h * e); }
      c.setTransform(e, 0, 0, e, 0, 0);
      c.clearRect(0, 0, w, h);
      c.strokeStyle = c.fillStyle = getComputedStyle(tela).color;
      const claro = raiz.dataset.tema === "claro" ? 1.25 : 1;
      for (let f = 0; f < 2; f++) for (let k = 0; k <= 16; k++) {
        const u = k / 16;
        c.globalAlpha = Math.min(1, (k === 0 ? .42 : k === 16 ? .18 : .045) * claro);
        c.beginPath();
        for (let x = 0; x <= w + 12; x += 12) {
          const s = x / 1120 + f * .9, alto = Math.sin(s * 3.1 - 1.1 + t * .11 + f * 1.9) * (52 + 14 * energia), corpo = 58 + 46 * Math.sin(s * 2.3 + t * .07 + f * 2.4);
          c.lineTo(x, h * .78 + f * 26 + alto + u * corpo);
        }
        c.stroke();
      }
      for (let i = 0; i < 26; i++) {
        const x = ((i * 379 + t * (5 + i % 4)) % (w + 40)) - 20, y = h * (.64 + ((i * 53) % 100) / 320) + Math.sin(t * .3 + i) * 10;
        c.globalAlpha = (.12 + .3 * ((i * 29) % 10) / 10) * claro;
        c.beginPath(); c.arc(x, y, .7 + (i % 3) * .5, 0, TAU); c.fill();
      }
      // motivo: linha atrás de texto solto atrapalha a leitura. O texto do kit já conta; marque o seu com data-calma. Bloco largo apaga a faixa inteira, senão sobram tocos nas margens
      const z = valores.tamanho / 100, longe = 9999;
      c.save();
      Object.assign(c, { globalAlpha: 1, globalCompositeOperation: "destination-out", fillStyle: "black", shadowColor: "black", shadowBlur: 36 * e, shadowOffsetX: longe * e }); // motivo: só a sombra desenha, então a borda some aos poucos
      document.querySelectorAll(":is([data-calma], .titulo, .fato, .rotulo, .falha, .vazio, .coisas, .tabela, .destinos, .pe, .obra .texto):not(dialog *)").forEach((a) => {
        const q = a.getBoundingClientRect(), largo = q.width / z > w * .45, x = largo ? -60 : q.left / z - 14, y = q.top / z - 14;
        if (q.width && y + q.height / z > h * .45 && y < h) c.fillRect(x - longe, y, largo ? w + 120 : q.width / z + 28, q.height / z + 28);
      });
      c.restore();
    }
    const vivo = () => valores.animar && !calmo() && !document.hidden && document.hasFocus();
    function anda(agora) {
      quadro = 0;
      if (agora - antes >= 33) {
        t += Math.min((agora - antes) / 1000, .1) * (.6 + energia * 2.4);
        energia += (alvo - energia) * .05;
        antes = agora;
        pinta();
      }
      if (vivo()) quadro = requestAnimationFrame(anda);
    }
    const acorda = () => { if (!quadro && vivo()) quadro = requestAnimationFrame(anda); };
    ["focus", "blur"].forEach((e) => addEventListener(e, acorda));
    ["scroll", "hashchange", "click", "input"].forEach((e) => addEventListener(e, () => { if (!quadro) requestAnimationFrame(pinta); }, true)); // motivo: com a onda parada, o texto ainda muda de lugar
    document.addEventListener("visibilitychange", acorda);
    ouvintes.push({ k: "animar", fn: acorda });
    new ResizeObserver(pinta).observe(tela);
    new MutationObserver(pinta).observe(raiz, { attributes: true, attributeFilter: ["data-tema", "data-cor"] });
    pinta();
    acorda();
    return { energia: (v) => { alvo = v; } }; // invariante: ligue a um sinal real do produto, de 0 a 1
  }

  /* ---------- camadas: um Esc fecha uma ---------- */
  const camadas = [];
  function abreCamada(fecha, donos) { camadas.push({ fecha, donos }); }
  function tiraCamada(fecha) { const i = camadas.findIndex((c) => c.fecha === fecha); if (i >= 0) camadas.splice(i, 1); }
  addEventListener("keydown", (e) => {
    if (e.key !== "Escape" || !camadas.length) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    som("voltar");
    camadas.at(-1).fecha();
  }, true);
  addEventListener("pointerdown", (e) => {
    const c = camadas.at(-1);
    if (c?.donos && !c.donos.some((d) => d.contains(e.target))) c.fecha();
  }, true);
  function setas(e, itens, eixo = "y") {
    const [antes, depois] = eixo === "y" ? ["ArrowUp", "ArrowDown"] : ["ArrowLeft", "ArrowRight"], i = itens.indexOf(document.activeElement);
    const vai = { [antes]: i - 1, [depois]: i + 1, Home: 0, End: itens.length - 1 }[e.key];
    if (vai === undefined) return null;
    e.preventDefault();
    const novo = itens[(vai + itens.length) % itens.length];
    novo.focus();
    som("mover");
    return novo;
  }
  addEventListener("focusin", () => { if (porTecla) som("mover"); });
  addEventListener("pointermove", (e) => { const i = e.target.closest?.('[role="menuitem"], [role="option"]'); if (i && i !== document.activeElement) i.focus({ preventScroll: true }); }); // motivo: ponteiro e teclado acendem o mesmo item

  /* ---------- ação: o próprio botão vira barra, confirma e volta ---------- */
  // antes(): confere o que a pessoa digitou. Devolveu falso, o botão não entra em carga
  function acao(botao, { icone: glifo, nome, indo, feito, antes, trabalho, aoFim, aoErro }) {
    const rosto = (g, t) => no("span", {}, icone(g), no("span", { texto: t }));
    const rostos = { parado: rosto(glifo, nome), carga: rosto(glifo, indo), feito: rosto("visto", feito), erro: rosto("fecha", "Falhou") };
    const texto = (f) => rostos[f].lastChild;
    botao.replaceChildren(no("span", { class: "troca" }, Object.values(rostos), no("span", { "aria-hidden": true }, icone(glifo), indo + " 100%"))); // motivo: o rosto mais largo reserva o lugar
    function fase(f) {
      if (f === "parado") botao.removeAttribute("data-fase"); else botao.dataset.fase = f;
      botao.toggleAttribute("data-completa", false);
      if (f === "carga") botao.setAttribute("aria-busy", "true"); else botao.removeAttribute("aria-busy");
      for (const [k, e] of Object.entries(rostos)) { e.toggleAttribute("data-vivo", k === f); e.setAttribute("aria-hidden", k !== f); }
    }
    const espera = (ms) => new Promise((ok) => setTimeout(ok, ms));
    async function roda() {
      if (botao.dataset.fase || botao.getAttribute("aria-disabled") === "true") return;
      if (antes && !antes()) return som("erro");
      const inicio = performance.now();
      let real = null, corre = true;
      texto("carga").textContent = indo;
      botao.style.setProperty("--feito", "0%");
      fase("carga");
      som("confirmar");
      (function passo() {
        if (!corre) return;
        // motivo: sem andamento real a barra diz só que o pedido foi aceito e para em 90%; com ele, o número é o medido
        const teto = Math.min((performance.now() - inicio) / TEMPOS.carga, 1), p = real === null ? teto * .9 : Math.min(real, teto);
        botao.style.setProperty("--feito", p * 100 + "%");
        if (real !== null) texto("carga").textContent = `${indo} ${Math.round(p * 100)}%`;
        requestAnimationFrame(passo);
      })();
      const [r] = await Promise.allSettled([Promise.resolve().then(() => trabalho((v) => { real = Math.max(real ?? 0, Math.min(v, 1)); })), espera(TEMPOS.carga)]);
      corre = false;
      if (r.status === "fulfilled") {
        botao.style.setProperty("--feito", "100%");
        if (real !== null) texto("carga").textContent = indo + " 100%";
        await espera(TEMPOS.completa);
        botao.toggleAttribute("data-completa", true);
        await new Promise((ok) => requestAnimationFrame(() => requestAnimationFrame(ok)));
        fase("feito");
        som("concluir");
        aoFim?.(r.value);
        await espera(TEMPOS.feito);
      } else {
        fase("erro");
        som("erro");
        aoErro?.(r.reason);
        await espera(TEMPOS.erro);
      }
      fase("parado");
    }
    fase("parado");
    botao.addEventListener("click", roda);
    return { roda, nome: (n) => { texto("parado").textContent = n; } };
  }

  /* ---------- grupo de opções: uma parada de Tab, setas laterais escolhem ---------- */
  function opcoes({ nome, itens, le, grava, id }) {
    const pastilha = no("i"), botoes = itens.map((o) => no("button", { type: "button", role: "radio", texto: o, onclick: () => escolhe(o) }));
    const trilho = no("div", { class: "trilho", role: "radiogroup", "aria-label": id ? null : nome, "aria-labelledby": id, style: `--n:${itens.length}` }, pastilha, botoes);
    function escolhe(o) { if (o !== le()) { grava(o); som("escolher"); } mostra(); }
    function mostra() {
      trilho.toggleAttribute("data-quebra", false);
      trilho.toggleAttribute("data-quebra", trilho.scrollWidth > trilho.clientWidth + 1); // motivo: letra grande em tela estreita
      botoes.forEach((b, i) => {
        const sim = itens[i] === le();
        b.setAttribute("aria-checked", sim);
        b.tabIndex = sim ? 0 : -1;
        if (sim && b.offsetWidth) for (const [k, v] of [["--l", b.offsetWidth], ["--x", b.offsetLeft], ["--y", b.offsetTop], ["--h", b.offsetHeight]]) trilho.style.setProperty(k, v + "px");
      });
    }
    trilho.addEventListener("keydown", (e) => { const b = setas(e, botoes, "x"); if (b) escolhe(itens[botoes.indexOf(b)]); });
    new ResizeObserver(mostra).observe(trilho);
    return Object.assign(trilho, { mostra });
  }

  /* ---------- linhas ---------- */
  let serie = 0;
  function lembra(def) { const i = recentes.indexOf(def.chave); if (i >= 0) recentes.splice(i, 1); recentes.unshift(def.chave); }
  function linha(def) {
    const id = "l" + ++serie, { chave, nome } = def, fmt = def.mostra || String, mostras = [];
    const rotulo = no("span", { class: "nome" }, no("span", { id, texto: nome })), detalhe = no("small", { id: id + "d" });
    const apoio = def.detalhe || (semPonteiro() && def.dica) || "", diz = (t) => { detalhe.hidden = !t; detalhe.textContent = t || ""; };
    rotulo.append(detalhe);
    diz(apoio);
    const le = def.le || (() => valor(chave));
    const segue = (fn, dono = e) => { if (!def.le) return ouve(chave, fn, dono); mostras.push(() => fn(le())); fn(le()); };
    const grava = (v) => { if (def.grava) { def.grava(v); mostras.forEach((f) => f()); } else { lembra(def); muda(chave, v); } def.aoMudar?.(v); };
    const peca = { def, rotulo, le, grava, segue, fmt };
    let e;
    if (def.tipo === "chave") {
      e = no("button", { type: "button", class: "linha", role: "switch", onclick: () => { if (e.getAttribute("aria-disabled")) return; grava(!le()); som(le() ? "ligar" : "desligar"); } }, rotulo, no("i", { class: "chave" }));
      segue((v) => e.setAttribute("aria-checked", v));
    } else if (def.tipo === "opcoes") {
      const t = opcoes({ nome, id, itens: def.itens.map(fmt), le: () => fmt(le()), grava: (o) => grava(def.itens.find((x) => fmt(x) === o)) });
      e = no("div", { class: "linha" }, rotulo, t);
      segue(t.mostra);
    } else if (def.tipo === "cores") {
      const qual = no("span"), discos = CORES.map((c) => no("button", { type: "button", role: "radio", "aria-label": c, "data-cor": c.toLowerCase(), onclick: () => { grava(c); som("escolher"); } }, icone("visto")));
      const grupo = no("div", { class: "cores", role: "radiogroup", "aria-labelledby": id, onkeydown: (ev) => setas(ev, discos, "x")?.click() }, discos);
      e = no("div", { class: "linha" }, rotulo, no("span", { class: "valor" }, qual), grupo);
      segue((v) => { qual.textContent = v; discos.forEach((d, i) => { d.setAttribute("aria-checked", CORES[i] === v); d.tabIndex = CORES[i] === v ? 0 : -1; }); });
    } else if (def.tipo === "faixa") {
      e = faixa(peca);
    } else if (def.tipo === "lista") {
      e = lista(peca);
    } else if (def.tipo === "acao") {
      const fio = no("i", { class: "anda" }), avanca = (p) => { if (!fio.isConnected) e.append(fio); fio.style.setProperty("--feito", p * 100 + "%"); };
      const faz = async () => {
        if (e.getAttribute("aria-disabled") || e.getAttribute("aria-busy")) return;
        som("confirmar");
        const r = def.faz({ linha: e, detalhe: diz, avanca });
        if (!r?.then) return;
        e.setAttribute("aria-busy", "true"); // motivo: o segundo clique não repete o trabalho
        try { await r; } finally { fio.remove(); e.removeAttribute("aria-busy"); }
      };
      e = no("button", { type: "button", class: "linha" + (def.sair ? " sair" : ""), onclick: faz }, rotulo, no("span", { class: "valor" }, icone(def.icone || "direita")));
    } else {
      e = no("div", { class: "linha fato" }, rotulo, no("span", { class: "valor", texto: def.valor }));
    }
    e.dataset.linha = nome;
    e.toggleAttribute("data-apoio", !!apoio);
    const botao = e.matches("button"), alvo = botao ? e : e.querySelector("input, [role=radiogroup]");
    if (!botao) alvo?.setAttribute("aria-describedby", detalhe.id);
    if (def.dica && apoio !== def.dica) {
      e.dataset.dica = def.dica;
      e.append(no("span", { id: id + "i", hidden: true, texto: def.dica }));
      alvo?.setAttribute("aria-describedby", `${botao ? "" : detalhe.id + " "}${id}i`);
    }
    if (def.travada) ouve(def.travada[0], (v) => {
      if (v) e.setAttribute("aria-disabled", "true"); else e.removeAttribute("aria-disabled");
      e.querySelectorAll(".trilho, .corre, button.numero").forEach((x) => { x.inert = !!v; });
      diz(v ? def.travada[1] : apoio);
    }, e);
    return Object.assign(e, { mostra: () => mostras.forEach((f) => f()) });
  }
  function faixa({ def, rotulo, le, grava, segue, fmt }) {
    const { nome, de, ate, passo = 1, fabrica } = def, f = (v) => (v - de) / (ate - de);
    const curso = no("input", { type: "range", min: de, max: ate, step: passo, "aria-label": nome });
    const numero = no("button", { type: "button", class: "numero" });
    const e = no("div", { class: "linha faixa" }, rotulo, numero, no("div", { class: "corre", style: `--fo:${f(fabrica)}` }, no("i"), no("i"), curso));
    const volta = () => { grava(fabrica); som("voltar"); };
    curso.addEventListener("input", () => grava(+curso.value));
    curso.addEventListener("change", () => som("escolher"));
    curso.addEventListener("dblclick", volta);
    curso.addEventListener("keydown", (ev) => { if (ev.key === "Delete") volta(); else if (ev.key === "Enter") { ev.preventDefault(); digita(); } });
    numero.addEventListener("click", () => {
      if (!semPonteiro()) return digita();
      const antes = le();
      if (antes === fabrica) return;
      volta();
      aviso(`${nome} voltou a ${fmt(fabrica)}`, { acao: "Desfazer", faz: () => grava(antes) });
    });
    function digita() {
      const campo = no("input", { class: "numero", inputmode: "decimal", "aria-label": nome, value: String(le()).replace(".", ",") });
      let pronto = false;
      const fecha = (vale) => {
        if (pronto) return;
        pronto = true; // motivo: tirar o campo focado dispara blur e chamaria de novo
        tiraCamada(desiste);
        const v = parseFloat(campo.value.replace(",", ".")), tinha = campo === document.activeElement;
        campo.replaceWith(numero);
        if (vale && !Number.isNaN(v)) grava(Math.min(ate, Math.max(de, v)));
        if (tinha) numero.focus();
      };
      const desiste = () => fecha(false);
      numero.replaceWith(campo);
      campo.select();
      abreCamada(desiste);
      campo.addEventListener("blur", () => fecha(true));
      campo.addEventListener("keydown", (ev) => { if (ev.key === "Enter") { ev.preventDefault(); som("escolher"); fecha(true); } }); // motivo: sem isso o mesmo Enter clica no número e reabre o campo
    }
    segue((v) => {
      curso.value = v;
      curso.setAttribute("aria-valuetext", fmt(v));
      numero.textContent = fmt(v);
      numero.setAttribute("aria-label", semPonteiro() ? `${nome}, ${fmt(v)}. Voltar a ${fmt(fabrica)}` : `${nome}, ${fmt(v)}. Digitar`);
      curso.parentElement.style.setProperty("--f", f(v));
    }, e);
    return e;
  }
  function lista({ def, rotulo, le, grava, segue, fmt }) {
    const { nome, itens } = def, qual = no("span");
    const e = no("button", { type: "button", class: "linha", "aria-haspopup": "listbox", "aria-expanded": "false" }, rotulo, no("span", { class: "valor" }, qual, icone("baixo")));
    let caixa = null;
    function fecha() {
      if (!caixa) return;
      const tinha = caixa.contains(document.activeElement);
      caixa.remove();
      caixa = null;
      e.setAttribute("aria-expanded", "false");
      tiraCamada(fecha);
      if (tinha) e.focus({ preventScroll: true });
    }
    function abre() {
      caixa = no("div", { class: "lista", role: "listbox", "aria-label": nome }, itens.map((o) => no("button", { type: "button", role: "option", tabindex: -1, "aria-selected": o === le(), texto: fmt(o), onclick: () => { grava(o); som("escolher"); fecha(); } })));
      caixa.addEventListener("keydown", (ev) => { if (ev.key === "Tab") fecha(); else setas(ev, [...caixa.children]); });
      e.after(caixa);
      e.setAttribute("aria-expanded", "true");
      abreCamada(fecha, [e, caixa]);
      caixa.scrollIntoView({ block: "nearest" });
      (caixa.querySelector('[aria-selected="true"]') || caixa.firstChild).focus({ preventScroll: true });
      som("abrir");
    }
    e.addEventListener("click", () => { if (caixa) fecha(); else if (!e.getAttribute("aria-disabled")) abre(); });
    e.addEventListener("keydown", (ev) => {
      const d = { ArrowLeft: -1, ArrowRight: 1 }[ev.key];
      if (!d || e.getAttribute("aria-disabled")) return;
      ev.preventDefault();
      grava(itens[(itens.indexOf(le()) + d + itens.length) % itens.length]);
      som("escolher");
    });
    segue((v) => { qual.textContent = fmt(v); }, e);
    return e;
  }

  /* ---------- formulário: rótulo em cima, erro embaixo no lugar reservado ---------- */
  // confere(valor) devolve a frase do erro ou nada. Os outros atributos vão para o input
  function entrada({ nome, ajuda = "", confere = () => "", ...atributos }) {
    const id = "e" + ++serie, campo = no("input", { id, "aria-describedby": id + "a", ...atributos }), apoio = no("p", { id: id + "a", texto: ajuda });
    const e = no("div", { class: "entrada" }, no("label", { for: id, texto: nome }), campo, apoio);
    function testa() {
      const erro = confere(campo.value.trim()) || "";
      apoio.textContent = erro || ajuda;
      campo.setAttribute("aria-invalid", !!erro);
      return !erro;
    }
    campo.addEventListener("blur", () => { if (campo.value) testa(); });
    campo.addEventListener("input", () => { if (campo.getAttribute("aria-invalid") === "true") testa(); });
    return Object.assign(e, { campo, testa });
  }
  function valida(...entradas) {
    const ruins = entradas.filter((e) => !e.testa());
    ruins[0]?.campo.focus();
    return !ruins.length;
  }

  /* ---------- ficha, colunas de lugar fixo e a ficha Aparência ---------- */
  const fichas = [];
  function ficha({ nome, icone: glifo, linhas, mais = [], extra }) {
    fichas.push({ nome, linhas: [...linhas, ...mais] });
    const id = "f" + ++serie, e = no("section", { class: "ficha", "aria-labelledby": id }, no("h2", { id }, icone(glifo), nome), linhas.map(linha));
    if (mais.length) {
      const resto = no("div", { class: "resto", hidden: true }, mais.map(linha)), seta = no("span", { class: "valor" }, icone("baixo"));
      const abre = no("button", { type: "button", class: "linha", "aria-expanded": "false", onclick: () => {
        resto.hidden = !resto.hidden;
        abre.setAttribute("aria-expanded", !resto.hidden);
        seta.replaceChildren(icone(resto.hidden ? "baixo" : "cima"));
        som(resto.hidden ? "voltar" : "abrir");
      } }, no("span", { class: "nome", texto: "Mais" }), seta);
      e.append(abre, resto);
    }
    if (extra) e.append(...[extra].flat());
    return e;
  }
  function grade(caixa, pecas, larga, media) {
    let colunas = 0;
    new ResizeObserver(() => {
      const n = +getComputedStyle(caixa).getPropertyValue("--colunas") || 3;
      if (n === colunas) return;
      colunas = n;
      const foco = document.activeElement, cols = Array.from({ length: n }, () => no("div", { class: "coluna" }));
      pecas.forEach((p, i) => cols[n === 3 ? larga[i] : n === 2 ? media[i] : 0].append(p));
      caixa.replaceChildren(...cols);
      if (pecas.some((p) => p.contains(foco))) foco.focus({ preventScroll: true });
    }).observe(caixa);
  }
  const aparencia = () => ficha({ nome: "Aparência", icone: TRACOS.sol, linhas: [
    { tipo: "opcoes", chave: "tema", nome: "Tema", itens: ["Escuro", "Claro", "Sistema"], palavras: "modo noturno dia contraste" },
    { tipo: "cores", chave: "cor", nome: "Cor", palavras: CORES.join(" ") },
    { tipo: "chave", chave: "sons", nome: "Sons da interface", palavras: "som barulho efeitos mudo" },
    { tipo: "chave", chave: "animar", nome: "Animar fundo", palavras: "onda movimento" },
    { tipo: "opcoes", chave: "tamanho", nome: "Tamanho", itens: [90, 100, 115, 130], mostra: (v) => v + "%", palavras: "zoom letra fonte escala" },
  ] });

  /* ---------- folha: no centro decide, à direita acompanha ---------- */
  let aberta = null, cedendo = false;
  const larga = () => innerWidth / valores.tamanho * 100 >= 900; // motivo: abaixo disso a tela não tem largura para ceder à folha
  addEventListener("resize", () => { if (cedendo && !larga()) aberta?.(); });
  function folha({ nome, texto, corpo = [], pe = [], lado, classe = "", aoFechar }) {
    aberta?.();
    const origem = document.activeElement, id = "d" + ++serie;
    const x = no("button", { type: "button", class: "ferramenta", "aria-label": "Fechar", onclick: () => { som("voltar"); fecha(); } }, icone("fecha"));
    const d = no("dialog", { class: `folha ${lado ? "lado" : ""} ${classe}`, "aria-labelledby": id }, no("header", {}, no("h2", { id, texto: nome }), x), texto && no("p", { texto }), corpo, pe.length ? no("footer", {}, pe) : null);
    function fecha() {
      if (!d.open) return;
      d.close();
      tiraCamada(fecha);
      aberta = null;
      cedendo = false;
      raiz.removeAttribute("data-cede");
      aoFechar?.();
      if (d.contains(document.activeElement) || document.activeElement === document.body) foca(origem);
      setTimeout(() => d.remove(), calmo() ? 20 : 440);
    }
    d.addEventListener("click", (e) => { if (e.target === d) { const r = d.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) fecha(); } });
    document.body.append(d);
    cedendo = !!lado && larga();
    raiz.toggleAttribute("data-cede", cedendo);
    if (cedendo) d.show(); else d.showModal(); // motivo: sem espaço para as duas, o foco não pode ficar atrás da folha
    x.focus({ preventScroll: true });
    aberta = fecha;
    abreCamada(fecha);
    som("abrir");
    return { fecha, caixa: d };
  }

  /* ---------- menu, dica e aviso ---------- */
  function posiciona(e, r, acima) {
    const z = valores.tamanho / 100, w = e.offsetWidth, h = e.offsetHeight, lw = innerWidth / z, lh = innerHeight / z;
    const cabe = r.bottom / z + 6 + h < lh - 8;
    e.style.left = Math.max(12, Math.min((acima ? r.left : r.right) / z - (acima ? 0 : w), lw - w - 12)) + "px";
    e.style.top = Math.max(8, cabe ? r.bottom / z + 6 : r.top / z - h - 6) + "px";
  }
  function menu(origem, itens, ponto) {
    const m = no("div", { class: "menu", role: "menu", popover: "manual" }, itens.map((i) => i ? no("button", { type: "button", role: "menuitem", tabindex: -1, class: i.sair ? "sair" : null, onclick: () => { fecha(); som("escolher"); i.faz(); } }, icone(i.icone), i.nome) : no("hr")));
    function fecha() { if (!m.isConnected) return; const tinha = m.contains(document.activeElement); m.remove(); tiraCamada(fecha); origem.setAttribute("aria-expanded", "false"); if (tinha) origem.focus({ preventScroll: true }); }
    m.addEventListener("keydown", (e) => { if (e.key === "Tab") { e.preventDefault(); fecha(); } else setas(e, [...m.querySelectorAll("button")]); });
    (origem.closest("dialog") || document.body).append(m);
    m.showPopover();
    posiciona(m, ponto ? new DOMRect(ponto.x, ponto.y, 0, 0) : origem.getBoundingClientRect(), !!ponto);
    origem.setAttribute("aria-expanded", "true");
    abreCamada(fecha, [m]);
    m.querySelector("button").focus({ preventScroll: true });
    som("abrir");
  }
  let balao = null, tique = 0;
  function dica(e) {
    const alvo = e.target.closest?.("[data-dica], .ferramenta[aria-label], .disco[aria-label]"), ja = balao?.alvo === alvo;
    if (ja && alvo) return;
    clearTimeout(tique);
    balao?.remove();
    balao = null;
    if (!alvo || e.pointerType === "touch" || (e.type === "focusin" && !porTecla)) return;
    tique = setTimeout(() => {
      if (!alvo.isConnected || camadas.some((c) => c.donos)) return;
      balao = Object.assign(no("div", { class: "dica", popover: "manual", texto: alvo.dataset.dica || alvo.getAttribute("aria-label") }), { alvo });
      (alvo.closest("dialog") || document.body).append(balao);
      balao.showPopover();
      posiciona(balao, alvo.getBoundingClientRect(), true);
    }, 500);
  }
  ["pointerover", "focusin", "pointerdown", "scroll"].forEach((t) => addEventListener(t, dica, true));
  let vivo = null;
  // aviso responde a um gesto ou a uma tarefa da pessoa que acabou. Falha fica até a pessoa fechar
  function aviso(texto, { acao: rotulo, faz, falha } = {}) {
    if (vivo?.classList.contains("falhou") && !falha) return;
    vivo?.remove();
    const some = () => { clearTimeout(relogio); a.remove(); if (vivo === a) vivo = null; };
    const origem = document.activeElement, desfaz = rotulo === "Desfazer";
    const a = no("div", { class: "aviso" + (falha ? " falhou" : ""), role: falha ? "alert" : "status", popover: "manual" }, icone(falha ? "alerta" : "visto"), no("span", { texto }),
      rotulo ? no("button", { type: "button", class: "botao menor", "aria-keyshortcuts": desfaz ? "Control+Z" : null, onclick: () => { some(); som("voltar"); foca(origem); faz(); } }, rotulo, desfaz && no("kbd", { texto: "Ctrl Z" }))
        : falha ? no("button", { type: "button", class: "ferramenta", "aria-label": "Fechar aviso", onclick: () => { some(); foca(origem); } }, icone("fecha")) : no("span"));
    let relogio;
    const conta = () => { clearTimeout(relogio); if (!falha) relogio = setTimeout(some, rotulo ? TEMPOS.desfazer : TEMPOS.aviso); };
    ["pointerenter", "focusin"].forEach((t) => a.addEventListener(t, () => clearTimeout(relogio)));
    ["pointerleave", "focusout"].forEach((t) => a.addEventListener(t, conta));
    (document.querySelector("dialog:modal") || document.body).append(a);
    a.showPopover();
    vivo = a;
    conta();
  }
  addEventListener("keydown", (e) => {
    const b = vivo?.querySelector('[aria-keyshortcuts="Control+Z"]');
    if (!b || !(e.ctrlKey || e.metaKey) || e.key.toLowerCase() !== "z" || e.target.closest('input:not([type="range"]), textarea, [contenteditable]')) return;
    e.preventDefault();
    b.click();
  });

  /* ---------- Central: acha e muda, sem sair da tela ---------- */
  function central({ dica: lembrete, primeiros, grupo, coisas = () => [], acoes = [] }) {
    const campo = no("input", { type: "search", placeholder: lembrete, "aria-label": lembrete, autocomplete: "off", spellcheck: "false" }), saida = no("div"), conta = no("p", { class: "so-leitor", role: "status" });
    let f = null;
    const linkCoisa = (c) => no("button", { type: "button", class: "coisa", "data-obra": true, onclick: () => { f.fecha(); c.faz(); } }, c.capa || icone(c.icone), no("span", { class: "nome" }, no("b", { texto: c.nome }), c.detalhe && no("small", { texto: c.detalhe })));
    function procura() {
      const q = plano(campo.value.trim()), blocos = [], todas = fichas.flatMap((g) => g.linhas.map((l) => ({ ...l, ficha: g.nome })));
      const bate = (...t) => q.split(/\s+/).every((p) => (" " + plano(t.filter(Boolean).join(" "))).includes(" " + p)); // motivo: casa pelo começo da palavra, senão "tema" acha "Sistema"
      const achadas = q ? todas.filter((l) => bate(l.nome, l.palavras, l.dica, l.ficha)) : [...new Set([...recentes, ...primeiros])].map((k) => todas.find((l) => l.chave === k)).filter(Boolean).slice(0, 4);
      for (const nome of new Set(achadas.slice(0, 8).map((l) => l.ficha))) blocos.push(no("h3", { texto: nome }), ...achadas.slice(0, 8).filter((l) => l.ficha === nome).map(linha));
      const obras = q ? coisas().filter((c) => bate(c.nome, c.detalhe)).slice(0, 5) : [], feitas = q ? acoes.filter((a) => bate(a.nome, a.palavras)) : [];
      if (obras.length) blocos.push(no("h3", { texto: grupo }), ...obras.map(linkCoisa));
      if (feitas.length) blocos.push(no("h3", { texto: "Ações" }), ...feitas.map(linkCoisa));
      if (!blocos.length) blocos.push(no("p", { class: "vazio" }, no("b", { texto: "Nada com esse nome" }), "Tente outra palavra, como tema ou volume."));
      saida.replaceChildren(...blocos);
      conta.textContent = q ? `${achadas.length + obras.length + feitas.length} resultados` : "";
    }
    const focaveis = () => [...saida.querySelectorAll('button:not([tabindex="-1"]), input')];
    campo.addEventListener("input", procura);
    function tecla(e) {
      if (e.target === campo && (e.key === "Enter" || e.key === "ArrowDown")) {
        e.preventDefault();
        const p = focaveis()[0];
        if (p?.dataset.obra !== undefined && e.key === "Enter") p.click(); else p?.focus();
      } else if (["ArrowUp", "ArrowDown"].includes(e.key) && saida.contains(e.target) && !e.target.closest('[role="listbox"]')) {
        if (e.key === "ArrowUp" && e.target === focaveis()[0]) { e.preventDefault(); campo.focus(); } else setas(e, focaveis());
      }
    }
    function chama() {
      if (f) return f.fecha();
      while (camadas.at(-1)?.donos) camadas.at(-1).fecha(); // motivo: uma camada por vez
      campo.value = "";
      procura();
      f = folha({ nome: "Buscar", classe: "central", corpo: [no("div", { class: "campo" }, icone("busca"), campo), conta, saida], aoFechar: () => { f = null; } });
      const topo = f.caixa.querySelector("header");
      f.caixa.querySelector(".campo").append(topo.querySelector(".ferramenta"));
      topo.classList.add("so-leitor");
      f.caixa.addEventListener("keydown", tecla);
      campo.focus();
    }
    addEventListener("keydown", (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); chama(); } });
    return { chama };
  }

  /* ---------- destinos: links de verdade, rolagem guardada, Alt+1 a Alt+6 ---------- */
  function destinos(nav, ao) {
    const links = [...nav.querySelectorAll("a")], corre = nav.querySelector("i"), rolagem = {};
    let atual = null;
    const marca = () => { const a = nav.querySelector("[aria-current]"); if (a) corre.style.setProperty("--x", a.offsetLeft + a.offsetWidth / 2 + "px"); };
    function vai() {
      const i = Math.max(0, links.findIndex((a) => a.hash === location.hash)), id = links[i].hash.slice(1);
      if (id === atual) return;
      const antes = links.findIndex((a) => a.hash === "#" + atual), saiu = atual && document.getElementById("lugar-" + atual), entra = document.getElementById("lugar-" + id);
      if (atual) aberta?.();
      const solto = document.activeElement === document.body || saiu?.contains(document.activeElement);
      if (saiu) rolagem[atual] = saiu.scrollTop;
      links.forEach((a) => { const l = document.getElementById("lugar-" + a.hash.slice(1)); l.hidden = l !== entra; });
      entra.scrollTop = rolagem[id] || 0;
      links.forEach((a, n) => { if (n === i) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); });
      if (atual) {
        entra.style.setProperty("--vem", (i > antes ? 14 : -14) + "px");
        entra.classList.remove("chega");
        void entra.offsetWidth;
        entra.classList.add("chega");
        if (solto) entra.focus({ preventScroll: true });
        som("aba");
      }
      atual = id;
      marca();
      ao?.(id);
    }
    addEventListener("hashchange", vai);
    new ResizeObserver(marca).observe(nav);
    addEventListener("keydown", (e) => {
      if (e.altKey && links[e.key - 1]) { e.preventDefault(); location.hash = links[e.key - 1].hash; }
      if (e.ctrlKey && e.key === ",") { e.preventDefault(); location.hash = links.at(-1).hash; }
    });
    vai();
  }

  return { TEMPOS, CORES, FORCA, TRACOS, no, icone, plano, foca, redesenha, valor, valores, muda, ouve, som, sintetiza, calar: (v) => { calado = v; }, fundo, acao, opcoes, linha, ficha, grade, aparencia, entrada, valida, folha, menu, aviso, central, destinos };
})();
