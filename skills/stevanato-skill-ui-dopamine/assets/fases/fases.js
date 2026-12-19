/* Fases do botão: máquina de fases, peças e saída de diálogo. Regra: references/fases.md. Pareia com fases.css (mesmos atributos e variáveis).
Uso: fases.montar(botao, { rotulos: { espera, carga, feito, erro } }); const f = fases.criar(botao); f.rodar(() => trabalho(), { curta, desfecho, aoRevelar }). */
var fases = (function () {
  'use strict';
  var NORMAL = { carga: 1000, curta: 1000, feito: 1000, feitoCurto: 1000, erro: 1800, assenta: 600, nega: 360, saida: 150 };
  // motivo: durações de CSS da troca de fase; o CSS não guarda ms crus, lê estas variáveis do botão
  var CSS_MS = { preencher: 160, rolo: 320, selo: 220, aro: 320, visto: 360, atraso: 220, folego: 1600, orbita: 3200, giro: 1400, tinta: 480, 'halo-ciclo': 1200 };
  var COM_ROTULO = ['espera', 'carga', 'feito', 'erro'];
  var SELO = '<span class="fase-orbita"><span class="fase-giro"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">' +
    '<circle class="aro-trilha" cx="12" cy="12" r="9" pathLength="100" stroke-linecap="butt"/>' +
    '<circle class="aro-arco" cx="12" cy="12" r="9" pathLength="100" stroke-linecap="round" transform="rotate(-90 12 12)"/></svg></span></span>' +
    '<svg class="fase-marca" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
    '<path class="marca-visto" d="m9 12 2 2 4-4" pathLength="100"/><path class="marca-falha" d="m9 9 6 6m0-6-6 6" pathLength="100"/></svg>';

  function ritmo() {
    return NORMAL;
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
    var geracao = 0;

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
      marcar('data-completa', false);
      marcar('data-fase', fase !== 'parado' && fase);
      marcar('data-ritmo', curta && 'curta');
      marcar('data-desfecho', desfecho);
      marcar('aria-busy', fase === 'carga');
      var lista = botao.querySelector('.fase-rotulos');
      if (lista) {
        var vivo = lista.querySelector('[data-rotulo="' + fase + '"]') ? fase : 'parado';
        lista.setAttribute('data-vivo', vivo);
        for (var item of lista.children) item.setAttribute('aria-hidden', String(item.dataset.rotulo !== vivo));
      }
    }

    async function andar(gen, curta, passos) {
      for (var i = 0; i < passos.length; i++) {
        if (gen !== geracao) return;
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
      if (p.fase === 'carga' || p.fase === 'feito') return undefined;
      var gen = ++geracao, curta = o.curta === true;
      aplicar('carga', curta);
      var feitoOTrabalho;
      try { feitoOTrabalho = Promise.resolve(trabalho()); } catch (e) { feitoOTrabalho = Promise.reject(e); }
      var r = ritmo();
      var res = (await Promise.allSettled([feitoOTrabalho, pausa(curta ? r.curta : r.carga)]))[0];
      if (gen !== geracao) return;
      if (res.status === 'rejected') {
        andar(gen, curta, erroPassos());
        return;
      }
      var desfecho;
      try {
        desfecho = (o.desfecho && o.desfecho(res.value)) || 'feito';
        if (desfecho === 'feito') {
          marcar('data-completa', true);
          var trilho = botao.querySelector('.fase-trilho');
          if (trilho) {
            await Promise.allSettled(trilho.getAnimations().map(function (a) { return a.finished; }));
            // motivo: o fim da transição pode anteceder a pintura do último quadro
            await new Promise(function (ok) { requestAnimationFrame(function () { requestAnimationFrame(ok); }); });
          }
          if (gen !== geracao) return;
        }
        if (o.aoRevelar) o.aoRevelar(res.value);
      } catch (e) {
        desfecho = 'erro';
      }
      if (gen !== geracao) return;
      if (desfecho === 'espera') aplicar('espera');
      else if (desfecho === 'feito') andar(gen, curta, [['feito', curta ? r.feitoCurto : r.feito], ['assenta', r.assenta, 'feito']]);
      else andar(gen, curta, erroPassos());
      return res.value;
    }

    return {
      fase: function () { return p.fase; },
      esperar: function () {
        if (p.fase === 'carga' || p.fase === 'feito') return;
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
        andar(gen, false, erroPassos());
      },
      rodar: rodar,
    };
  }

  async function fecharComSaida(d) {
    if (!d || d.hasAttribute('data-saindo')) return;
    var ms = ritmo().saida;
    d.style.setProperty('--fase-fecha', ms + 'ms');
    d.setAttribute('data-saindo', '');
    await pausa(ms);
    d.removeAttribute('data-saindo');
    d.close();
  }

  return { ritmo: ritmo, montar: montar, criar: criar, fecharComSaida: fecharComSaida };
})();
// bundler: troque `var fases =` por `export const fases =` na 1ª linha de código (ou acrescente `export { fases };` aqui) e importe onde usar.
