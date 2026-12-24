/* Exemplo Vitrola: um acervo de vinil inventado, com dados e trabalho simulados. Mostra como compor as peças de kit.js. */
(() => {
  "use strict";
  const { no, icone, linha, ficha, muda, valor, valores, ouve, som } = Kit, $ = (id) => document.getElementById(id);
  const G = {
    tocar: "M8 5.5v13l10.5-6.5z", pausa: "M9 5.5v13M15 5.5v13", faixas: "M4 6h16M4 12h16M4 18h9", grade: "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z",
    som: "M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM15.5 9a4 4 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11", agulha: "M18 3v9l-7 7M9 17l4 4M18 3a1 1 0 1 0 0-.01",
    entrada: "M12 3v11m-4-4 4 4 4-4M4 17v3h16v-3", corte: "M4 12h3m3 0h4m3 0h3M12 4v3m0 3v4m0 3v3", caixa: "M4 8h16v12H4zM3 4h18v4H3zM10 12h4", lixo: "M5 7h14M10 7V4h4v3M7 7l1 13h8l1-13M10.5 11v5M13.5 11v5",
    disco: "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm0-7a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z", copia: "M12 15V4m-4 4 4-4 4 4M5 13v6h14v-6", lapis: "M4 20h4L19 9l-4-4L4 16zM13 7l4 4", fila: "M4 6h11M4 12h11M4 18h7M19 12v7m-3.5-3.5h7",
  };
  Object.entries({ volume: 70, normaliza: true, virada: "Avisar", saida: "Caixas da sala", emenda: 2, mono: false, entrada: "Toca-discos", ganho: 3, corta: true, silencio: -48, formato: "FLAC", tocando: false, gravando: false, modo: "Capas", filtro: "Todos" })
    .forEach(([k, v]) => { valores[k] ??= v; });
  valores.tocando = valores.gravando = false;

  /* capas desenhadas por regra: um motivo e um matiz por disco. Sem desenho, a capa traz o título */
  const cor = (l, c, h) => `oklch(${l} ${c} ${h})`, pinta = (d, cheio) => `<path d="${d}" fill="${cheio}"/>`, bola = (x, y, r, cheio) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${cheio}"/>`;
  const MOTIVOS = [
    (h) => bola(138, 74, 34, cor(.78, .05, 70)) + [0, 1, 2, 3].map((i) => pinta(`M0 ${108 + i * 24}q50 ${-16 + i * 5} 100 0t100 0V200H0z`, cor(.4 - i * .07, .055, h))).join(""),
    (h) => [92, 72, 52, 32].map((r, i) => bola(0, 200, r * 2, cor(.34 + i * .1, .05, h + i * 9))).join(""),
    (h) => pinta("M0 0h200L0 200z", cor(.5, .06, h)) + pinta("M200 0v200H60z", cor(.32, .05, h + 14)) + pinta("M120 200 200 90v110z", cor(.72, .06, h + 30)),
    (h) => [0, 1, 2, 3, 4, 5, 6, 7].map((i) => `<rect x="${i * 25}" y="${26 + Math.abs(3.5 - i) * 18}" width="17" height="200" fill="${cor(.38 + i * .045, .055, h)}"/>`).join(""),
    (h) => bola(46, 100, 21, cor(.74, .05, h)) + bola(56, 100, 21, cor(.25, .04, h)) + bola(154, 100, 21, cor(.74, .05, h)) + bola(144, 100, 21, cor(.25, .04, h)) + bola(100, 100, 24, cor(.8, .05, h)),
    (h) => pinta("M0 120q60-60 120-20t80-30v130H0z", cor(.56, .065, h)) + pinta("M0 156q70-46 130-10t70-20v74H0z", cor(.4, .06, h)) + bola(60, 58, 18, cor(.82, .05, h + 20)),
  ];
  const DISCOS = [
    ["Sala Vazia", "Nina e os Postes", "Lado A, faltam 9 min", 4, 256, 9], ["Quatro Voltas", "Os Relojoeiros", "Lado B, faltam 6 min", 1, 48, 12], ["Dunas", "Irene Sal", "Falta digitalizar", 5, 76, 10],
    ["Luz de Serviço", "Turno da Noite", "Ouvido há 3 dias", null, 0, 8], ["Arame", "Duo Farpa", "Ouvido na semana passada", 2, 20, 7], ["Depois da Chuva", "Quinteto Telhado", "Ouvido em novembro", 3, 158, 11],
    ["Marés de Inverno", "Trio Cais", "Lado B, faltam 14 min", 0, 222, 10], ["Rua sem Saída", "Coro do Mercado", "Falta digitalizar", null, 0, 9], ["Persianas", "Lia Ventura Trio", "Ouvido em outubro", 3, 296, 8],
    ["Farol Apagado", "Banda do Cais Norte", "Ouvido em agosto", 0, 180, 9], ["Terceiro Turno", "Turno da Noite", "Falta digitalizar", 2, 340, 10], ["Lua de Zinco", "Quinteto Telhado", "Ouvido em julho", 4, 84, 11],
  ].map(([nome, artista, estado, motivo, h, n]) => ({ nome, artista, estado, motivo, h, n }));
  const desenho = (d) => { const s = icone(""); s.setAttribute("viewBox", "0 0 200 200"); s.innerHTML = `<rect width="200" height="200" fill="${cor(.25, .04, d.h)}"/>` + MOTIVOS[d.motivo](d.h); return s; };
  const capa = (d, titulo = true) => no("span", { class: "capa" }, d.motivo === null ? (titulo ? no("b", { texto: d.nome }) : null) : desenho(d));

  /* ---------- ouvir ---------- */
  const mares = DISCOS.find((d) => d.nome === "Marés de Inverno"), pulso = Kit.fundo($("onda"));
  let atual = mares;
  document.querySelector(".selo").append(desenho(mares));
  $("tracos").append(...Array.from({ length: 10 }, (_, i) => no("i", { class: i < 7 ? "foi" : i === 7 ? "agora" : null })));
  const tocar = $("tocar"), nomeTocar = [no("span", { texto: "Continuar o lado B" }), no("span", { texto: "Pausar" })], rostos = nomeTocar.map((n, i) => no("span", {}, icone(i ? G.pausa : G.tocar), n));
  tocar.replaceChildren(no("span", { class: "troca" }, rostos));
  tocar.addEventListener("click", () => { som("confirmar"); muda("tocando", !valor("tocando")); });
  ouve("tocando", (v) => {
    rostos.forEach((e, i) => { e.toggleAttribute("data-vivo", i === +v); e.setAttribute("aria-hidden", i !== +v); });
    document.documentElement.toggleAttribute("data-tocando", v);
    setTimeout(() => Kit.calar(v || valor("gravando")), 400); // motivo: a interface cala enquanto o produto toca ou grava
    pulso.energia(v ? .9 : .25);
  });
  function toca(d) {
    atual = d;
    document.querySelector("#lugar-ouvir .titulo").textContent = d.nome;
    $("fato").textContent = `${d.artista} · ${d.estado.startsWith("Lado") ? d.estado.toLowerCase() : "lado A, do começo"}`;
    document.querySelector(".selo").replaceChildren(d.motivo === null ? desenho({ ...d, motivo: 1, h: 250 }) : desenho(d));
    nomeTocar[0].textContent = d.estado.startsWith("Lado B") ? "Continuar o lado B" : d.estado.startsWith("Lado A") ? "Continuar o lado A" : "Tocar o lado A";
    location.hash = "#ouvir";
    muda("tocando", true);
  }
  const NOMES = ["Maré baixa", "Sal grosso", "Carta ao faroleiro", "Quebra-mar", "Vento terral", "Rede vazia", "Boia 9", "Água-viva", "Neblina no cais", "Volta do barco", "Âncora", "Porto"];
  function mostraFaixas(d) {
    const f = Kit.folha({ nome: "Faixas", texto: `${d.nome}, ${d.artista}`, lado: true, corpo: no("ul", { class: "coisas" }, NOMES.slice(0, d.n).map((n, i) =>
      no("li", {}, no("button", { type: "button", class: "coisa", "aria-current": d === mares && i === 7 ? "true" : null, onclick: () => { f.fecha(); toca(d); } },
        icone(d === mares && i === 7 ? G.som : G.disco), no("span", { class: "nome" }, no("b", { texto: n }), no("small", { texto: i < d.n / 2 ? "Lado A" : "Lado B" })), no("small", { texto: `${3 + (i * 7) % 4}:${String((i * 17) % 60).padStart(2, "0")}` }))))) });
  }
  $("faixas").addEventListener("click", () => mostraFaixas(atual));
  $("mais").addEventListener("click", () => opcoesDe(atual, $("mais")));

  /* ---------- estante ---------- */
  function opcoesDe(d, origem, ponto) {
    Kit.menu(origem, [
      { icone: G.tocar, nome: "Tocar do começo", faz: () => toca(d) }, { icone: G.faixas, nome: "Ver faixas", faz: () => mostraFaixas(d) }, { icone: G.fila, nome: "Pôr na fila", faz: () => Kit.aviso(`${d.nome} está na fila`) }, { icone: G.lapis, nome: "Editar dados", faz: () => dados(d) },
      null, { icone: G.caixa, nome: "Tirar da estante", faz: () => tira(d) }, { icone: G.lixo, nome: "Apagar a cópia digital", sair: true, faz: () => apaga(d) },
    ], ponto);
  }
  function tira(d) {
    const i = DISCOS.indexOf(d);
    DISCOS.splice(i, 1);
    lista();
    Kit.aviso(`${d.nome} saiu da estante`, { acao: "Desfazer", faz: () => { DISCOS.splice(i, 0, d); lista(); } });
  }
  // folha que edita um registro: le e grava falam com o disco, e nada vai para a preferência
  function dados(d) {
    const liga = (campo, padrao) => ({ le: () => d[campo] ?? padrao, grava: (v) => { d[campo] = v; } });
    Kit.folha({ nome: "Dados do disco", texto: `${d.nome}, ${d.artista}`, lado: true, corpo: [
      linha({ tipo: "opcoes", nome: "Estado", itens: ["Inteiro", "Riscado", "Empenado"], ...liga("fisico", "Inteiro") }),
      linha({ tipo: "lista", nome: "Prateleira", itens: ["Sala, alto", "Sala, baixo", "Corredor", "Emprestado"], ...liga("onde", "Sala, alto") }),
      linha({ tipo: "chave", nome: "Capa original", ...liga("original", true) }),
      linha({ tipo: "faixa", nome: "Ganho deste disco", de: -6, ate: 6, fabrica: 0, mostra: (v) => (v > 0 ? "+" : "") + v + " dB", ...liga("ganho", 0) }),
    ] });
  }
  function apaga(d) {
    const f = Kit.folha({ nome: "Apagar a cópia digital", texto: `O arquivo de ${d.nome} sai do computador e não volta. O disco continua na estante.`,
      corpo: [["Faixas", String(d.n)], ["Tamanho", "412 MB"]].map(([nome, v]) => linha({ tipo: "fato", nome, valor: v })),
      pe: [no("button", { type: "button", class: "botao menor", onclick: () => { som("voltar"); f.fecha(); } }, "Cancelar"), no("button", { type: "button", class: "botao menor sair", onclick: () => { f.fecha(); Kit.aviso(`A cópia de ${d.nome} foi apagada`); } }, icone(G.lixo), "Apagar a cópia")] });
  }
  function obra(d) {
    const e = no("li", { class: "obra" });
    const abre = no("button", { type: "button", onclick: () => mostraFaixas(d) }, capa(d), no("span", { class: "texto" }, d.motivo === null ? null : no("b", { texto: d.nome }), no("small", { texto: d.estado })));
    if (d.motivo === null) abre.setAttribute("aria-label", `${d.nome}, ${d.estado}`);
    e.append(abre, no("button", { type: "button", class: "botao menor disco", "aria-label": `Tocar ${d.nome}`, onclick: () => { som("confirmar"); toca(d); } }, icone(G.tocar)));
    e.addEventListener("contextmenu", (ev) => { ev.preventDefault(); opcoesDe(d, abre, { x: ev.clientX, y: ev.clientY }); });
    return e;
  }
  const FILTROS = { Todos: () => true, "Pela metade": (d) => d.estado.startsWith("Lado"), "Sem cópia": (d) => d.estado.startsWith("Falta") };
  const busca = no("input", { type: "search", placeholder: "Filtrar", "aria-label": "Filtrar a estante", oninput: () => lista() });
  const seletor = (chave, nome, itens) => { const t = Kit.opcoes({ nome, itens, le: () => valor(chave), grava: (v) => muda(chave, v) }); ouve(chave, () => { t.mostra(); lista(); }); return t; };
  function lista() {
    if (!$("discos")) return;
    Kit.redesenha($("volta"), DISCOS.slice(0, 6).map(obra));
    const q = Kit.plano(busca.value.trim()), ve = DISCOS.filter((d) => FILTROS[valor("filtro")](d) && Kit.plano(d.nome + " " + d.artista).includes(q));
    if (!ve.length) {
      Kit.redesenha($("discos"), no("div", { class: "vazio" }, icone(G.disco), no("b", { texto: q ? "Nenhum disco com esse nome" : "Nenhum disco aqui" }), "Limpe o filtro para ver a estante inteira.",
        no("button", { type: "button", class: "botao", onclick: () => { busca.value = ""; som("voltar"); muda("filtro", "Todos"); busca.focus(); } }, "Limpar filtro")));
    } else if (valor("modo") === "Capas") Kit.redesenha($("discos"), no("ul", { class: "estante" }, ve.map(obra)));
    else Kit.redesenha($("discos"), no("ul", { class: "coisas" }, ve.map((d) => {
      const mais = no("button", { type: "button", class: "ferramenta", "aria-label": `Mais opções de ${d.nome}`, "aria-haspopup": "menu", onclick: () => opcoesDe(d, mais) }, icone("pontos"));
      return no("li", {}, no("button", { type: "button", class: "coisa", "data-ancora": d.nome, onclick: () => mostraFaixas(d) }, capa(d, false), no("span", { class: "nome" }, no("b", { texto: d.nome }), no("small", { texto: d.artista })), no("small", { texto: d.estado })), mais);
    })));
  }
  $("barra").append(seletor("filtro", "Mostrar", Object.keys(FILTROS)), no("label", { class: "campo" }, icone("busca"), busca), no("span", { class: "cresce" }), seletor("modo", "Modo de ver", ["Capas", "Lista"]));

  /* ---------- digitalizar ---------- */
  const trilha = $("trilha"), cortes = [138, 290, 418, 566];
  for (let x = 4; x < 700; x += 5) {
    const perto = Math.min(...cortes.map((c) => Math.abs(c - x))), a = perto < 7 ? 2 : (18 + 74 * Math.abs(Math.sin(x * .021) * Math.cos(x * .13 + 1)) + 14 * Math.abs(Math.sin(x * .9))) * Math.min(1, perto / 26);
    trilha.innerHTML += `<path d="M${x} ${120 - a}V${120 + a}" opacity=".6"/>`;
  }
  trilha.innerHTML += cortes.map((x) => `<path class="corte" d="M${x} 6V234" stroke-dasharray="4 5" opacity=".9"/>`).join("");
  ouve("corta", (v) => trilha.querySelectorAll(".corte").forEach((c) => { c.style.display = v ? "" : "none"; }));
  const curso = $("curso"), falha = $("falha-gravar"), sinal = no("i", { class: "nivel", role: "img", "aria-label": "Nível de entrada", style: "--v:58%" }), preso = ["gravando", "Muda depois de digitalizar"];
  $("mesa-fichas").append(
    ficha({ nome: "Entrada", icone: G.entrada, extra: sinal, linhas: [
      { tipo: "lista", chave: "entrada", nome: "Aparelho", itens: ["Toca-discos", "Linha 2, sem cabo", "Microfone da sala"], travada: preso, palavras: "fonte cabo usb" },
      { tipo: "faixa", chave: "ganho", nome: "Ganho", de: -12, ate: 12, fabrica: 0, mostra: (v) => (v > 0 ? "+" : "") + v + " dB", dica: "Aumenta ou reduz o sinal antes de gravar", palavras: "volume de entrada" },
    ] }),
    ficha({ nome: "Faixas", icone: G.corte, linhas: [
      { tipo: "chave", chave: "corta", nome: "Cortar no silêncio", travada: preso, palavras: "separar dividir" },
      { tipo: "faixa", chave: "silencio", nome: "Silêncio abaixo de", de: -70, ate: -30, fabrica: -48, mostra: (v) => v + " dB", dica: "O que ficar abaixo deste nível separa uma faixa da outra" },
      { tipo: "opcoes", chave: "formato", nome: "Arquivo", itens: ["FLAC", "WAV", "MP3"], palavras: "formato exportar" },
    ] }),
  );
  ouve("entrada", (v) => { falha.hidden = true; sinal.style.setProperty("--v", v.includes("sem cabo") ? "0%" : "58%"); });
  let feito = 0;
  Kit.acao($("digitaliza"), {
    icone: G.disco, nome: "Digitalizar o lado B", indo: "Digitalizando", feito: "Lado B guardado",
    trabalho: async (avanca) => {
      falha.hidden = true;
      if (valor("entrada").includes("sem cabo")) throw new Error("Sem sinal na Linha 2. Ligue o cabo ou escolha outro aparelho.");
      muda("gravando", true);
      Kit.calar(true);
      for (feito = 0; feito <= 100; feito++) { avanca(feito / 100); mostraCurso(); await new Promise((ok) => setTimeout(ok, 90)); }
    },
    aoFim: () => { muda("gravando", false); mostraCurso(); $("fato-gravar").textContent = "Irene Sal · 5 faixas salvas agora, 238 MB"; if (location.hash !== "#gravar") Kit.aviso("Lado B de Dunas guardado", { acao: "Ver", faz: () => { location.hash = "#gravar"; } }); },
    aoErro: (e) => { muda("gravando", false); falha.replaceChildren(icone("alerta"), e.message); falha.hidden = false; },
  });
  ouve("gravando", (v) => { Kit.calar(v || valor("tocando")); pulso.energia(v || valor("tocando") ? .9 : .25); });
  function mostraCurso() {
    curso.hidden = !valor("gravando") || location.hash === "#gravar"; // motivo: no lugar do trabalho o botão já diz o andamento
    curso.replaceChildren(icone(G.disco), no("span", { texto: `Digitalizando ${Math.min(feito, 100)}%` }));
  }

  /* ---------- ajustes ---------- */
  Kit.grade($("grade"), [
    ficha({ nome: "Som", icone: G.som, linhas: [
      { tipo: "lista", chave: "saida", nome: "Saída", itens: ["Caixas da sala", "Fone na mesa", "Padrão do sistema"], palavras: "alto-falante fone aparelho" },
      { tipo: "faixa", chave: "volume", nome: "Volume", de: 0, ate: 100, fabrica: 70, mostra: (v) => v + "%", palavras: "som altura" },
      { tipo: "chave", chave: "normaliza", nome: "Igualar o volume dos discos", dica: "Discos antigos soam mais baixo. O ajuste não muda o arquivo.", palavras: "normalizar replaygain" },
    ], mais: [
      { tipo: "faixa", chave: "emenda", nome: "Emendar faixas", de: 0, ate: 8, fabrica: 0, mostra: (v) => v + " s", palavras: "crossfade transição" },
      { tipo: "chave", chave: "mono", nome: "Juntar os canais", dica: "Útil para disco mono e para ouvir com um fone só", palavras: "mono estéreo" },
    ] }),
    ficha({ nome: "Escuta", icone: G.agulha, linhas: [
      { tipo: "opcoes", chave: "virada", nome: "No fim do lado", itens: ["Avisar", "Virar", "Parar"], palavras: "lado B automático" },
      { tipo: "acao", nome: "Agulha", detalhe: "212 de 500 horas de uso", icone: G.agulha, palavras: "trocar cápsula",
        faz: () => Kit.folha({ nome: "Agulha", texto: "Faltam 288 horas. No ritmo de hoje, a troca fica para maio.", corpo: [linha({ tipo: "fato", nome: "Trocada em", valor: "Março de 2026" }), linha({ tipo: "fato", nome: "Uso por semana", valor: "14 h" })] }) },
    ] }),
    Kit.aparencia(),
    ficha({ nome: "Sistema", icone: G.caixa, linhas: [
      { tipo: "acao", nome: "Guardar cópia do acervo", detalhe: "Última cópia hoje, 9:12", icone: G.copia, palavras: "backup salvar", faz: async ({ detalhe, avanca }) => {
        for (let i = 0; i <= 100; i += 4) { avanca(i / 100); detalhe(`Copiando ${i}%`); await new Promise((ok) => setTimeout(ok, 45)); }
        detalhe("Cópia guardada agora");
        som("concluir");
      } },
      { tipo: "fato", nome: "Versão", valor: "2.4.0" },
    ] }),
  ], [0, 1, 2, 1], [0, 1, 1, 0]);

  const busco = Kit.central({ dica: "Buscar ajuste ou disco", grupo: "Discos", primeiros: ["volume", "tema", "saida", "virada"],
    coisas: () => DISCOS.map((d) => ({ nome: d.nome, detalhe: d.artista, capa: capa(d, false), faz: () => mostraFaixas(d) })),
    acoes: [{ nome: "Digitalizar um disco", palavras: "gravar vinil copiar", icone: G.disco, faz: () => { location.hash = "#gravar"; } }] });
  $("buscar").addEventListener("click", busco.chama);
  Kit.destinos(document.querySelector(".destinos"), mostraCurso);
})();
