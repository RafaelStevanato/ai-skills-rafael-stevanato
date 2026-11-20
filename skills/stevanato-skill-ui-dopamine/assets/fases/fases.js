/* Fases do botão: máquina de fases, peças e saída de diálogo. Regra: references/fases.md. Pareia com fases.css (mesmos atributos e variáveis).
Uso: fases.montar(botao, { rotulos: { espera, carga, feito, erro } }); const f = fases.criar(botao); f.rodar(() => trabalho(), { curta, livre, desfecho, aoRevelar }). */
var fases = (function () {
  'use strict';
  var NORMAL = { carga: 1200, curta: 500, feito: 1400, feitoCurto: 1000, erro: 1800, assenta: 600, nega: 360, saida: 150 };
  // motivo: com movimento reduzido não há giro nem pulso: as fases trocam na hora pelos estados finais, então o tempo de ler fica e o resto encolhe
  var REDUZIDO = { carga: 400, curta: 150, feito: 900, feitoCurto: 900, erro: 1800, assenta: 0, nega: 0, saida: 0 };
  // motivo: durações de CSS da troca de fase; o CSS não guarda ms crus, lê estas variáveis do botão
  var CSS_MS = { rolo: 320, selo: 220, aro: 320, visto: 360, atraso: 220, folego: 1600, orbita: 3200, giro: 1400, tinta: 480, 'halo-ciclo': 1200 };
  var COM_ROTULO = ['espera', 'carga', 'feito', 'erro'];
  var SELO = '<span class="fase-orbita"><span class="fase-giro"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">' +
    '<circle class="aro-trilha" cx="12" cy="12" r="9" pathLength="100" stroke-linecap="butt"/>' +
    '<circle class="aro-arco" cx="12" cy="12" r="9" pathLength="100" stroke-linecap="round" transform="rotate(-90 12 12)"/></svg></span></span>' +
    '<svg class="fase-marca" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
    '<path class="marca-visto" d="m9 12 2 2 4-4" pathLength="100"/><path class="marca-falha" d="m9 9 6 6m0-6-6 6" pathLength="100"/></svg>';

  // motivo: lê a preferência a cada chamada; o operador pode ligá-la com a tela aberta
  function ritmo() {
    return window.matchMedia('(prefers-reduced-motion: reduce)').matches ? REDUZIDO : NORMAL;
  }

  function pausa(ms) {
    return new Promise(function (ok) { window.setTimeout(ok, ms); });
  }

  function no(tag, classe, filhos) {
    var e = document.createElement(tag);
    if (classe) e.className = classe;
    (filhos || []).forEach(function (f) { e.append(f); });
    return e;
  }

  function gravar(botao, curta) {
    var r = ritmo(), s = botao.style;
    for (var k in CSS_MS) s.setProperty('--fase-' + k, CSS_MS[k] + 'ms');
    s.setProperty('--fase-carga', (curta ? r.curta : r.carga) + 'ms');
    s.setProperty('--fase-assenta', r.assenta + 'ms');
    s.setProperty('--fase-nega', r.nega + 'ms');
  }

  // motivo: a tinta abre do centro do ícone; o botão (position: relative) guarda `--fase-cx` e a tinta o lê
  function medir(botao) {
    var i = botao.querySelector('.fase-icone');
    if (i) botao.style.setProperty('--fase-cx', i.offsetLeft + i.offsetWidth / 2 + 'px');
  }

  function montar(botao, opcoes) {
    if (botao.querySelector(':scope > .fase-trilho')) return botao;
    var rotulos = (opcoes && opcoes.rotulos) || {};
    var svg = botao.querySelector(':scope > svg');
    var lado = svg ? Math.round(svg.getBoundingClientRect().width) || 14 : 14;
    var texto = Array.prototype.filter.call(botao.childNodes, function (n) { return n !== svg; })
      .map(function (n) { return n.textContent; }).join('').trim();
    botao.classList.add('fase');
    botao.replaceChildren();
    var peca = function (c) { var e = no('span', c); e.setAttribute('aria-hidden', 'true'); botao.append(e); };
    ['fase-trilho', 'fase-folego', 'fase-tinta'].forEach(peca);
    if (svg) {
      var selo = no('span', 'fase-selo');
      selo.innerHTML = SELO;
      var icone = no('span', 'fase-icone', [no('span', 'fase-glifo', [svg]), selo]);
      icone.setAttribute('aria-hidden', 'true');
      icone.style.setProperty('--fase-lado', lado + 'px');
      botao.append(icone);
    }
    if (texto) {
      var lista = no('span', 'fase-rotulos');
      lista.setAttribute('data-vivo', 'parado');
      var rotulo = function (f, t) {
        var e = no('span');
        e.setAttribute('data-rotulo', f);
        if (f !== 'parado') e.setAttribute('aria-hidden', 'true');
        e.textContent = t;
        lista.append(e);
      };
      rotulo('parado', texto);
      COM_ROTULO.forEach(function (f) { if (rotulos[f]) rotulo(f, rotulos[f]); });
      botao.append(lista);
    }
    gravar(botao, false);
    medir(botao);
    return botao;
  }

  function criar(botao) {
    var p = { fase: 'parado', curta: false, desfecho: null };
    // invariante: cada rodada tem um número; relógio e continuação de rodada velha não mexem na fase
    var geracao = 0, naCarga = false;

    function marcar(nome, valor) {
      if (valor) botao.setAttribute(nome, valor === true ? 'true' : valor);
      else botao.removeAttribute(nome);
    }

    function aplicar(fase, curta, desfecho) {
      curta = curta === true;
      desfecho = desfecho || null;
      if (p.fase === fase && p.curta === curta && p.desfecho === desfecho) return;
      p = { fase: fase, curta: curta, desfecho: desfecho };
      gravar(botao, curta);
      medir(botao);
      marcar('data-fase', fase !== 'parado' && fase);
      marcar('data-ritmo', curta && 'curta');
      marcar('data-desfecho', desfecho);
      marcar('aria-busy', fase === 'carga');
      var lista = botao.querySelector('.fase-rotulos');
      if (lista) lista.setAttribute('data-vivo', COM_ROTULO.indexOf(fase) >= 0 && lista.querySelector('[data-rotulo="' + fase + '"]') ? fase : 'parado');
    }

    // motivo: passo de 0 ms é pulado (movimento reduzido), senão a fase piscaria por 1 quadro; o fim sempre volta a `parado`
    async function andar(gen, curta, passos) {
      for (var i = 0; i < passos.length; i++) {
        if (gen !== geracao) return;
        if (passos[i][1] === 0) continue;
        aplicar(passos[i][0], curta, passos[i][2]);
        await pausa(passos[i][1]);
      }
      if (gen === geracao) aplicar('parado');
    }

    function erroPassos() {
      var r = ritmo();
      return [['erro', r.erro], ['assenta', r.assenta, 'erro']];
    }

    async function rodar(trabalho, o) {
      o = o || {};
      if (naCarga && !o.livre) return undefined;
      var gen = ++geracao, curta = o.curta === true;
      naCarga = true;
      aplicar('carga', curta);
      var feitoOTrabalho;
      try { feitoOTrabalho = Promise.resolve(trabalho()); } catch (e) { feitoOTrabalho = Promise.reject(e); }
      var r = ritmo();
      var res = (await Promise.allSettled([feitoOTrabalho, pausa(curta ? r.curta : r.carga)]))[0];
      var atual = gen === geracao;
      if (atual) naCarga = false;
      if (res.status === 'rejected') {
        if (atual) andar(gen, curta, erroPassos());
        return undefined;
      }
      // invariante: `aoRevelar` e a fase nova saem no mesmo bloco síncrono; roda também com rodada mais nova
      var desfecho;
      try {
        desfecho = (o.desfecho && o.desfecho(res.value)) || 'feito';
        if (o.aoRevelar) o.aoRevelar(res.value);
      } catch (e) {
        desfecho = 'erro';
      }
      if (atual) {
        var d = ritmo();
        if (desfecho === 'espera') aplicar('espera');
        else if (desfecho === 'erro') andar(gen, curta, erroPassos());
        else andar(gen, curta, [['feito', curta ? d.feitoCurto : d.feito], ['assenta', d.assenta, 'feito']]);
      }
      return res.value;
    }

    return {
      fase: function () { return p.fase; },
      esperar: function () {
        if (p.fase === 'carga') return;
        geracao++;
        aplicar('espera');
      },
      soltar: function () {
        if (p.fase !== 'espera') return;
        geracao++;
        aplicar('parado');
      },
      negar: function () {
        if (p.fase !== 'parado') return;
        andar(++geracao, false, [['nega', ritmo().nega]]);
      },
      falhar: function () {
        var gen = ++geracao;
        naCarga = false;
        andar(gen, false, erroPassos());
      },
      rodar: rodar,
    };
  }

  // motivo: a saída é por opacidade (`[data-saindo]` em fases.css); com movimento reduzido fecha na hora
  async function fecharComSaida(d) {
    if (!d || d.hasAttribute('data-saindo')) return;
    var ms = ritmo().saida;
    if (ms === 0) { d.close(); return; }
    d.style.setProperty('--fase-fecha', ms + 'ms');
    d.setAttribute('data-saindo', '');
    await pausa(ms);
    d.removeAttribute('data-saindo');
    d.close();
  }

  return { ritmo: ritmo, montar: montar, criar: criar, fecharComSaida: fecharComSaida };
})();
// bundler: troque `var fases =` por `export const fases =` na 1ª linha de código (ou acrescente `export { fases };` aqui) e importe onde usar.
