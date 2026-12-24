/* Exemplo Roda Livre: ordens de uma oficina de bicicletas inventada. Mostra números que filtram, tabela, folha que edita um registro e formulário. */
(() => {
  "use strict";
  const { no, icone, linha, ficha, muda, valor, valores, ouve, som } = Kit, $ = (id) => document.getElementById(id);
  const G = { fila: "M5 5h14v15H5zM9 10h6M9 14h4", mao: "M14 6a4 4 0 0 0-5 5l-5 5 4 4 5-5a4 4 0 0 0 5-5l-3 2-3-3z", visto: "m5 12.5 4.5 4.5L19 7.5", saiu: "M4 12h13m-5-5 5 5-5 5M20 5v14", lixo: "M5 7h14M10 7V4h4v3M7 7l1 13h8l1-13" };
  const ESTADOS = ["A fazer", "Na bancada", "Pronta", "Entregue"], PASSO = { "A fazer": "Pôr na bancada", "Na bancada": "Marcar pronta", Pronta: "Entregar" }, GLIFO = { "A fazer": G.fila, "Na bancada": G.mao, Pronta: G.visto, Entregue: G.saiu };
  const HORAS = ["11:00", "12:00", "14:00", "15:30", "17:00", "18:00"], real = (v) => v.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
  // fixtures no formato previsto da API
  const ORDENS = [
    [311, "Marta Siqueira", "Troca de corrente e cassete, aro 29", "Entregue", "09:30", 342, true], [312, "Helena Prado", "Revisão completa, bicicleta de estrada", "Pronta", "11:00", 280, false],
    [313, "Maria Aparecida dos Santos Albuquerque de Oliveira Figueiredo", "Freio dianteiro sem pressão", "Pronta", "12:00", 95, true], [314, "Caio Brandão", "Centrar roda traseira", "Na bancada", "14:00", 60, false],
    [315, "Entregas Lemos", "Pneu e câmara, seis bicicletas de carga", "Na bancada", "15:30", 1284.5, false], [316, "Renata Couto", "Instalar cadeirinha", "A fazer", "17:00", 0, true], [317, "Joaquim Teles", "Barulho no movimento central", "A fazer", "18:00", 150, false],
  ].map(([id, cliente, servico, estado, hora, preco, paga]) => ({ id, cliente, servico, estado, hora, preco, paga }));
  Object.entries({ folga: 30, avisa: true, sinal: "Peças" }).forEach(([k, v]) => { valores[k] ??= v; });
  let filtro = "Todas";
  Kit.fundo($("onda"));

  const busca = no("input", { type: "search", placeholder: "Filtrar", "aria-label": "Filtrar ordens", oninput: () => tabela() });
  $("barra").append(no("label", { class: "campo" }, icone("busca"), busca));
  function numeros() {
    const um = (nome, n, texto) => no("button", { type: "button", "data-ancora": "n-" + nome, "aria-pressed": filtro === nome, onclick: () => { filtro = filtro === nome ? "Todas" : nome; som("escolher"); tudo(); } }, no("b", { texto: n }), texto);
    const falta = ORDENS.filter((o) => !o.paga).reduce((s, o) => s + o.preco, 0), vem = ORDENS.find((o) => o.estado !== "Entregue");
    Kit.redesenha($("numeros"), um("Todas", real(falta), `a receber em ${ORDENS.length} ordens`), ESTADOS.map((e) => um(e, String(ORDENS.filter((o) => o.estado === e).length), e)));
    $("fato").textContent = vem ? `Próxima retirada às ${vem.hora}, ${vem.cliente}` : "Nenhuma retirada pendente hoje";
  }
  function tabela() {
    const q = Kit.plano(busca.value.trim()), ve = ORDENS.filter((o) => (filtro === "Todas" || o.estado === filtro) && Kit.plano(`${o.cliente} ${o.servico} ${o.id}`).includes(q));
    if (!ve.length) return Kit.redesenha($("ordens"), no("div", { class: "vazio" }, icone(G.fila), no("b", { texto: "Nenhuma ordem neste filtro" }),
      no("button", { type: "button", class: "botao", onclick: () => { filtro = "Todas"; busca.value = ""; som("voltar"); tudo(); busca.focus(); } }, "Limpar filtro")));
    Kit.redesenha($("ordens"), no("table", { class: "tabela ordens" },
      no("thead", {}, no("tr", {}, ["Retirada", "Cliente e serviço", "Estado"].map((t) => no("th", { texto: t })), no("th", { class: "conta", texto: "Valor" }),
        no("th", {}, no("span", { class: "so-leitor", texto: "Próximo passo" })), no("th", {}, no("span", { class: "so-leitor", texto: "Mais" })))),
      no("tbody", {}, ve.map((o) => {
        const mais = no("button", { type: "button", class: "ferramenta", "data-ancora": "mais-" + o.id, "aria-label": `Mais opções da ordem ${o.id}`, "aria-haspopup": "menu", onclick: () => Kit.menu(mais, [
          ...ESTADOS.filter((e) => e !== o.estado).map((e) => ({ icone: GLIFO[e], nome: `Mudar para ${e.toLowerCase()}`, faz: () => anda(o, e) })),
          null, { icone: G.lixo, nome: "Cancelar ordem", sair: true, faz: () => cancela(o) },
        ]) }, icone("pontos"));
        return no("tr", {}, no("td", { texto: o.hora }), no("td", {}, no("button", { type: "button", class: "abre", "data-ancora": "abre-" + o.id, onclick: () => abre(o) }, no("b", { texto: o.cliente }), no("small", { texto: o.servico }))),
          no("td", {}, no("span", { class: "estado" }, icone(GLIFO[o.estado]), o.estado)), no("td", { class: "conta" }, o.preco ? real(o.preco) : "Cortesia", o.preco ? no("small", { texto: o.paga ? " paga" : " a receber" }) : null),
          no("td", {}, PASSO[o.estado] ? no("button", { type: "button", class: "botao menor", "data-ancora": "passo-" + o.id, onclick: () => { som("confirmar"); anda(o, ESTADOS[ESTADOS.indexOf(o.estado) + 1]); } }, PASSO[o.estado]) : null), no("td", {}, mais));
      }))));
  }
  const tudo = () => { numeros(); tabela(); };
  function anda(o, novo) {
    const antes = o.estado;
    o.estado = novo;
    tudo();
    Kit.aviso(`Ordem ${o.id}: ${novo.toLowerCase()}`, { acao: "Desfazer", faz: () => { o.estado = antes; tudo(); } });
  }
  function cancela(o) {
    const i = ORDENS.indexOf(o);
    ORDENS.splice(i, 1);
    tudo();
    Kit.aviso(`Ordem ${o.id} cancelada`, { acao: "Desfazer", faz: () => { ORDENS.splice(i, 0, o); tudo(); } });
  }
  // le e grava falam com o registro: nada vai para a preferência
  function abre(o) {
    const liga = (campo) => ({ le: () => o[campo], grava: (v) => { o[campo] = v; tudo(); } });
    const f = Kit.folha({ nome: `Ordem ${o.id}`, texto: o.cliente, lado: true, corpo: [
      linha({ tipo: "fato", nome: "Serviço", valor: o.servico }), linha({ tipo: "opcoes", nome: "Estado", itens: ESTADOS, ...liga("estado") }),
      linha({ tipo: "lista", nome: "Retirada", itens: HORAS.includes(o.hora) ? HORAS : [o.hora, ...HORAS], ...liga("hora") }), linha({ tipo: "chave", nome: "Paga", detalhe: o.preco ? real(o.preco) : "Cortesia", ...liga("paga") }),
      linha({ tipo: "acao", nome: "Cancelar ordem", icone: G.lixo, sair: true, faz: () => { f.fecha(); cancela(o); } }),
    ] });
  }
  function nova() {
    const falta = (frase) => (v) => v ? "" : frase, guarda = no("button", { type: "button", class: "botao principal menor" }), causa = no("p", { class: "falha", role: "alert", hidden: true });
    const quem = Kit.entrada({ nome: "Cliente", autocomplete: "name", confere: falta("Escreva o nome de quem vai retirar.") }), oque = Kit.entrada({ nome: "Serviço", autocomplete: "off", confere: falta("Diga o que fazer na bicicleta.") });
    const hora = Kit.entrada({ nome: "Retirada", type: "time", value: "17:00", confere: falta("Escolha a hora.") }), preco = Kit.entrada({ nome: "Valor em reais", inputmode: "decimal", autocomplete: "off", ajuda: "Vazio é cortesia" });
    const f = Kit.folha({ nome: "Nova ordem", lado: true, corpo: [quem, oque, no("div", { class: "entradas" }, hora, preco), causa], pe: [guarda] });
    Kit.acao(guarda, { icone: "visto", nome: "Guardar ordem", indo: "Guardando", feito: "Guardada", antes: () => Kit.valida(quem, oque, hora),
      trabalho: async () => { causa.hidden = true; if (!navigator.onLine) throw new Error("Sem internet. Ligue o Wi-Fi e guarde de novo."); await new Promise((ok) => setTimeout(ok, 500)); },
      aoFim: () => { ORDENS.push({ id: 318, cliente: quem.campo.value.trim(), servico: oque.campo.value.trim(), estado: "A fazer", hora: hora.campo.value, preco: parseFloat(preco.campo.value.replace(/\./g, "").replace(",", ".")) || 0, paga: false }); tudo(); setTimeout(() => f.fecha(), 1000); },
      aoErro: (e) => { causa.replaceChildren(icone("alerta"), e.message); causa.hidden = false; } });
    quem.campo.focus();
  }
  $("nova").addEventListener("click", nova);
  tudo();

  Kit.grade($("grade"), [
    ficha({ nome: "Ordens", icone: G.mao, linhas: [
      { tipo: "faixa", chave: "folga", nome: "Pronta antes da retirada", de: 0, ate: 120, passo: 5, fabrica: 30, mostra: (v) => v + " min", palavras: "folga prazo" },
      { tipo: "opcoes", chave: "sinal", nome: "Pedir sinal", itens: ["Nunca", "Peças", "Metade"], palavras: "entrada adiantamento" },
      { tipo: "chave", chave: "avisa", nome: "Avisar atraso", dica: "Avisa quando a hora passa e a ordem não está pronta", palavras: "alerta" },
    ] }),
    Kit.aparencia(),
  ], [0, 1], [0, 1]);
  const c = Kit.central({ dica: "Buscar ordem ou ajuste", grupo: "Ordens", primeiros: ["tema", "folga", "sinal", "avisa"],
    coisas: () => ORDENS.map((o) => ({ nome: o.cliente, detalhe: `${o.hora}, ${o.servico}`, icone: GLIFO[o.estado], faz: () => abre(o) })),
    acoes: [{ nome: "Nova ordem", palavras: "criar registrar", icone: "mais", faz: nova }] });
  $("buscar").addEventListener("click", c.chama);
  Kit.destinos(document.querySelector(".destinos"));
})();
