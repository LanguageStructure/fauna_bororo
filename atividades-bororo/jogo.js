/* Atividades Bororo — jogo "Só as vogais" / "Só as consoantes".
 * A página define window.MODO = "vogais" ou "consoantes" antes de carregar este arquivo.
 * Cada pergunta mostra a imagem e três palavras escritas só com vogais (ou só com consoantes);
 * a criança escolhe a que corresponde à imagem. Depois a palavra inteira aparece.
 */
(function () {
  const MODO = window.MODO === "consoantes" ? "consoantes" : "vogais";
  const POR_RODADA = 8;
  const ehVogal = l => VOGAIS.includes(l);
  const mostra = l => (MODO === "vogais" ? ehVogal(l) : !ehVogal(l));
  const mascara = w => [...w].map(l => (mostra(l) ? l : "_")).join("");

  // Sorteio com semente (a ficha impressa e o gabarito saem sempre iguais para o mesmo tema).
  function rng(semente) {
    let s = semente >>> 0;
    return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  }
  function embaralha(lista, r) {
    const a = lista.slice();
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }
  // Três opções com máscaras diferentes entre si (ex.: "pori" e "paro" têm as mesmas consoantes p_r_).
  function opcoesPara(item, itens, r) {
    const vistas = new Set([mascara(item.palavra)]);
    const outras = [];
    // prefere palavras de tamanho parecido, para a criança olhar as letras e não só o tamanho
    const candidatas = embaralha(itens.filter(x => x !== item), r)
      .sort((a, b) => Math.abs(a.palavra.length - item.palavra.length) - Math.abs(b.palavra.length - item.palavra.length));
    for (const c of candidatas) {
      const m = mascara(c.palavra);
      if (!vistas.has(m)) { vistas.add(m); outras.push(c); }
      if (outras.length === 2) break;
    }
    return embaralha([item, ...outras], r);
  }

  function azulejos(palavra, revelar) {
    return [...palavra].map(l => {
      const tipo = ehVogal(l) ? "v" : "c";
      if (mostra(l) || revelar) return `<span class="letra ${tipo}${!mostra(l) ? " revelada" : ""}">${l}</span>`;
      return `<span class="letra oculta" aria-hidden="true">_</span>`;
    }).join("");
  }
  const falado = w => [...mascara(w)].map(l => (l === "_" ? "espaço" : l)).join(", ");

  // ---------- estado ----------
  const params = new URLSearchParams(location.search);
  let tema = TEMAS[params.get("tema")] ? params.get("tema") : "objetos";
  let rodada = [], pos = 0, acertosDePrimeira = 0, errouNesta = false;

  const $ = s => document.querySelector(s);
  const palco = $("#jogo");

  function botoesTema() {
    $("#temas").innerHTML = Object.entries(TEMAS).map(([k, t]) =>
      `<button type="button" data-tema="${k}" aria-pressed="${k === tema}">${t.titulo}</button>`).join("");
    $("#temas").querySelectorAll("button").forEach(b => b.onclick = () => {
      tema = b.dataset.tema; history.replaceState(null, "", "?tema=" + tema); botoesTema(); novaRodada(); montaFicha();
    });
  }

  function novaRodada() {
    const r = rng(Date.now());
    const itens = TEMAS[tema].itens;
    rodada = embaralha(itens, r).slice(0, POR_RODADA).map(item => ({ item, opcoes: opcoesPara(item, itens, r) }));
    pos = 0; acertosDePrimeira = 0;
    mostraPergunta();
  }

  function progresso() {
    return `<div class="progresso" aria-label="Pergunta ${pos + 1} de ${rodada.length}">` +
      rodada.map((_, i) => `<span class="${i < pos ? "feito" : i === pos ? "agora" : ""}"></span>`).join("") + `</div>`;
  }

  function mostraPergunta() {
    errouNesta = false;
    const { item, opcoes } = rodada[pos];
    const credito = item.credito ? `<figcaption>Foto: ${item.credito}</figcaption>` : "";
    palco.innerHTML = progresso() + `
      <div class="palco">
        <figure class="figura"><img src="${item.img}" alt="Imagem para adivinhar"> ${credito}</figure>
        <div>
          <p class="pergunta">Qual palavra é desta imagem? As palavras estão escritas <b>só com as ${MODO}</b>.</p>
          <div class="opcoes">${opcoes.map((o, i) =>
            `<button type="button" class="opcao" data-i="${i}" aria-label="Opção ${i + 1}: ${falado(o.palavra)}">${azulejos(o.palavra, false)}</button>`).join("")}</div>
          <div class="resposta" aria-live="polite"></div>
          <div class="acoes"></div>
        </div>
      </div>`;
    palco.querySelectorAll(".opcao").forEach(b => b.onclick = () => escolhe(b, opcoes[+b.dataset.i] === item));
  }

  function escolhe(botao, certo) {
    if (!certo) { errouNesta = true; botao.classList.add("errada"); botao.disabled = true; return; }
    const { item } = rodada[pos];
    if (!errouNesta) acertosDePrimeira++;
    palco.querySelectorAll(".opcao").forEach(b => (b.disabled = true));
    botao.classList.add("certa");
    botao.innerHTML = azulejos(item.palavra, true);
    const audio = item.audio ? `<button type="button" class="ouvir">🔊 ouvir</button>` : "";
    palco.querySelector(".resposta").innerHTML =
      `<div class="palavra" lang="bor">${item.palavra}</div><div class="pt">${item.pt}${audio}</div>`;
    if (item.audio) {
      const som = new Audio(item.audio);
      palco.querySelector(".ouvir").onclick = () => { som.currentTime = 0; som.play(); };
      som.play().catch(() => {});
    }
    const ultima = pos === rodada.length - 1;
    palco.querySelector(".acoes").innerHTML = `<button type="button" class="btn principal">${ultima ? "Ver resultado" : "Próxima →"}</button>`;
    const prox = palco.querySelector(".acoes .btn");
    prox.focus();
    prox.onclick = () => { if (ultima) fim(); else { pos++; mostraPergunta(); } };
  }

  function fim() {
    const n = rodada.length, a = acertosDePrimeira;
    const est = a === n ? 3 : a >= n * 0.6 ? 2 : 1;
    palco.innerHTML = `<div class="fim">
      <div class="estrelas" aria-label="${est} estrelas">${"★".repeat(est)}${"☆".repeat(3 - est)}</div>
      <h2>Você acertou ${a} de ${n} na primeira tentativa!</h2>
      <div class="opcoes" style="max-width:520px;margin:0 auto 18px">${rodada.map(r =>
        `<div class="opcao" style="cursor:default">${azulejos(r.item.palavra, true)} <span class="pt" style="font-size:16px;color:var(--cinza)">${r.item.pt}</span></div>`).join("")}</div>
      <button type="button" class="btn principal" id="denovo">Jogar de novo</button>
    </div>`;
    $("#denovo").onclick = novaRodada;
  }

  // ---------- ficha A4 para imprimir (com gabarito) ----------
  function montaFicha() {
    const itens = TEMAS[tema].itens;
    const r = rng(MODO === "vogais" ? 7 : 11);
    const lista = embaralha(itens, r).slice(0, 8).map(item => ({ item, opcoes: opcoesPara(item, itens, r) }));
    const titulo = MODO === "vogais" ? "Só as vogais" : "Só as consoantes";
    const instr = MODO === "vogais"
      ? "Olhe a imagem. As palavras abaixo estão escritas só com as vogais (a, e, i, o, u). Circule a palavra certa e escreva a palavra inteira na linha."
      : "Olhe a imagem. As palavras abaixo estão escritas só com as consoantes. Circule a palavra certa e escreva a palavra inteira na linha.";
    const creditos = lista.filter(x => x.item.credito).map(x => `${x.item.pt}: ${x.item.credito}`).join(" · ");
    const folha = gab => `<section class="folha">
        <h1>${titulo} · ${TEMAS[tema].titulo}${gab ? " — Gabarito" : ""}</h1><div class="faixa"></div>
        ${gab ? "" : `<div class="campos"><span>Nome:</span><span>Escola:</span><span>Data:</span></div>`}
        <p class="instr">${instr}</p>
        <div class="grade">${lista.map((x, i) => `<div class="item">
            <img src="${x.item.img}" alt="">
            <div><div class="n">${i + 1}.</div><ol>${x.opcoes.map(o =>
              `<li class="${gab && o === x.item ? "certa" : ""}">${mascara(o.palavra).split("").join(" ")}</li>`).join("")}</ol>
              <div class="n" style="margin-top:3mm">${gab ? `<b lang="bor" style="font-size:13pt;color:#C81F2D">${x.item.palavra}</b> — ${x.item.pt}` : "_______________________"}</div></div>
          </div>`).join("")}</div>
        ${creditos ? `<p class="creditos">Fotos: ${creditos}.</p>` : `<p class="creditos">Ilustrações provisórias. Plataforma Boe Eno Moto.</p>`}
      </section>`;
    $("#ficha").innerHTML = folha(false) + folha(true);
  }

  botoesTema();
  novaRodada();
  montaFicha();
  $("#imprimir").onclick = () => window.print();
})();
