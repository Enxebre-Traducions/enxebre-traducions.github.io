// Tema, filtros da grella, escaparate, compartir e comentarios

(() => {
  const raiz = document.documentElement;
  const escuroDoSistema = window.matchMedia("(prefers-color-scheme: dark)");
  const temaActual = () => raiz.dataset.theme || (escuroDoSistema.matches ? "dark" : "light");

  // ---------- Tema ----------
  document.querySelectorAll("[data-cambiar-tema]").forEach((boton) => {
    boton.addEventListener("click", () => {
      const novo = temaActual() === "dark" ? "light" : "dark";
      raiz.dataset.theme = novo;
      try { localStorage.setItem("tema", novo); } catch (e) {}
      avisarGiscus();
    });
  });
  escuroDoSistema.addEventListener("change", () => { if (!raiz.dataset.theme) avisarGiscus(); });

  // ---------- Filtros ----------
  // Cada sección ten os seus: plataforma (ou todas) e orde (novidades, A-Z, Z-A).
  document.querySelectorAll("[data-filtros]").forEach((filtros) => {
    const seccion = filtros.closest("section");
    const grella = seccion && seccion.querySelector("[data-grella]");
    if (!grella) return;
    const sistema = filtros.querySelector("[data-sistema]");
    const orde = filtros.querySelector("[data-orde]");
    const soXei = filtros.querySelector("[data-so-xei]");
    const baleiro = seccion.querySelector("[data-baleiro]");
    const tarxetas = [...grella.querySelectorAll(".tarxeta")];
    const aplicar = () => {
      const s = sistema.value;
      let visibles = 0;
      tarxetas.forEach((t) => {
        const ok = (!s || t.dataset.sistema.split("|").includes(s)) && (!soXei || !soXei.checked || t.dataset.xei === "si");
        t.hidden = !ok;
        if (ok) visibles++;
      });
      const porTitulo = (a, b) => a.dataset.titulo.localeCompare(b.dataset.titulo, "gl");
      const ordenadas = [...tarxetas].sort(
        orde.value === "az" ? porTitulo
        : orde.value === "za" ? (a, b) => porTitulo(b, a)
        : (a, b) => b.dataset.data.localeCompare(a.dataset.data));
      grella.append(...ordenadas);
      if (baleiro) baleiro.hidden = visibles > 0;
    };
    sistema.addEventListener("change", aplicar);
    orde.addEventListener("change", aplicar);
    if (soXei) soXei.addEventListener("change", aplicar);
    // ao volver atrás o navegador recorda o escollido
    aplicar();
  });

  // ---------- Escaparate da portada ----------
  // Pasa ao chou polas capturas en galego de todas as fichas: saen todas antes de repetir, e non van
  // dúas seguidas do mesmo xogo. Párase co rato enriba, co foco dentro ou coa lapela agochada; se o
  // sistema pide menos movemento, queda a primeira que toque (escóllea o guión de index.html).
  const escaparate = document.querySelector("[data-escaparate]");
  if (escaparate) {
    const diapos = [...escaparate.querySelectorAll("[data-diapo]")];
    const quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const DURACION = 6500, ORIXINAL = 1800;
    const motivos = new Set();
    let actual = Math.max(0, diapos.findIndex((d) => d.classList.contains("activa")));
    let cola = [], temporizador = null, volta = null;

    const barallar = (lista, previa) => {
      const resto = [...lista], orde = [];
      for (let i = resto.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [resto[i], resto[j]] = [resto[j], resto[i]];
      }
      while (resto.length) {
        const outro = resto.findIndex((i) => diapos[i].dataset.titulo !== diapos[previa].dataset.titulo);
        [previa] = resto.splice(Math.max(0, outro), 1);
        orde.push(previa);
      }
      return orde;
    };
    const seguinte = () => {
      if (!cola.length) cola = barallar(diapos.keys(), actual);
      amosar(cola.shift());
    };

    const amosar = (i) => {
      clearTimeout(volta);
      diapos[actual].classList.remove("activa", "amosa-orixinal");
      actual = i;
      const d = diapos[actual];
      d.classList.add("activa");
      diapos.forEach((x, j) => {
        x.setAttribute("aria-hidden", String(j !== actual));
        x.tabIndex = j === actual ? 0 : -1;
      });
      if (!quieto && d.classList.contains("con-orixinal")) {
        d.classList.add("amosa-orixinal");
        volta = setTimeout(() => d.classList.remove("amosa-orixinal"), ORIXINAL);
      }
    };
    const programar = () => {
      clearInterval(temporizador);
      if (!quieto && !motivos.size && diapos.length > 1) temporizador = setInterval(seguinte, DURACION);
    };
    const parar = (motivo, si) => { if (si) motivos.add(motivo); else motivos.delete(motivo); programar(); };

    diapos.forEach((d) => { d.hidden = false; });
    escaparate.dataset.listo = "";
    escaparate.addEventListener("mouseenter", () => parar("rato", true));
    escaparate.addEventListener("mouseleave", () => parar("rato", false));
    escaparate.addEventListener("focusin", () => parar("foco", true));
    escaparate.addEventListener("focusout", () => parar("foco", false));
    document.addEventListener("visibilitychange", () => parar("agochada", document.hidden));
    cola = barallar([...diapos.keys()].filter((i) => i !== actual), actual);
    amosar(actual);
    programar();
  }

  // ---------- Compartir ----------
  // As redes son ligazóns e funcionan sen JS; aquí só «Copiar a ligazón» e o menú de compartir do sistema.
  document.querySelectorAll("[data-redes]").forEach((redes) => {
    const aviso = redes.querySelector("[data-redes-aviso]");
    const copiar = redes.querySelector("[data-copiar]");
    if (copiar && navigator.clipboard && window.isSecureContext) {
      redes.querySelector("[data-copiar-caixa]").hidden = false;
      const texto = copiar.querySelector("[data-copiar-texto]");
      const orixinal = texto.innerHTML;
      let volta = null;
      copiar.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(copiar.dataset.copiar);
        } catch (e) {
          aviso.textContent = "Non se puido copiar a ligazón";
          return;
        }
        clearTimeout(volta);
        copiar.dataset.feito = "";
        if (redes.classList.contains("redes-abaixo")) texto.textContent = "Copiada";
        aviso.textContent = "Ligazón copiada";
        volta = setTimeout(() => {
          delete copiar.dataset.feito;
          texto.innerHTML = orixinal;
          aviso.textContent = "";
        }, 2000);
      });
    }
    const nativo = redes.querySelector("[data-nativo]");
    if (nativo && navigator.share) {
      redes.querySelector("[data-nativo-caixa]").hidden = false;
      nativo.addEventListener("click", () => {
        navigator.share({ title: nativo.dataset.titulo, url: nativo.dataset.url }).catch(() => {});
      });
    }
  });

  // ---------- Comentarios novos ----------
  // Na portada márcase «novo» o que se comentou desde que este navegador abriu por última vez a
  // ficha dese xogo (ou, se nunca a abriu, desde a primeira visita á web). Só vive neste navegador.
  const CHAVE_LIDOS = "comentarios-lidos";
  let lidos = {};
  try { lidos = JSON.parse(localStorage.getItem(CHAVE_LIDOS)) || {}; } catch (e) {}
  if (typeof lidos !== "object") lidos = {};
  const gardarLidos = () => { try { localStorage.setItem(CHAVE_LIDOS, JSON.stringify(lidos)); } catch (e) {} };
  if (!lidos._desde) { lidos._desde = new Date().toISOString(); gardarLidos(); }
  document.querySelectorAll("[data-comentario-data]").forEach((el) => {
    const visto = Date.parse(lidos[el.dataset.comentarioFio] || lidos._desde);
    if (Date.parse(el.dataset.comentarioData) > visto) {
      el.classList.add("novo");
      el.querySelectorAll("[data-marca-novo]").forEach((marca) => { marca.hidden = false; });
    }
  });

  // ---------- Comentarios (giscus) ----------
  const caixaGiscus = document.querySelector("[data-giscus]");
  const temaGiscus = () => (temaActual() === "dark" ? "dark_dimmed" : "light");
  function avisarGiscus() {
    const marco = document.querySelector("iframe.giscus-frame");
    if (marco) marco.contentWindow.postMessage({ giscus: { setConfig: { theme: temaGiscus() } } }, "https://giscus.app");
  }
  if (caixaGiscus) {
    const d = caixaGiscus.dataset;
    const s = document.createElement("script");
    s.src = "https://giscus.app/client.js";
    s.async = true;
    s.crossOrigin = "anonymous";
    const atributos = {
      "data-repo": d.repo,
      "data-repo-id": d.repoId,
      "data-category": d.category,
      "data-category-id": d.categoryId,
      "data-mapping": "specific",
      "data-term": d.term,
      "data-strict": "1",
      "data-reactions-enabled": "1",
      "data-emit-metadata": "0",
      "data-input-position": "top",
      "data-theme": temaGiscus(),
      "data-lang": d.lang,
      "data-loading": "lazy",
    };
    Object.entries(atributos).forEach(([k, v]) => s.setAttribute(k, v));
    caixaGiscus.appendChild(s);
    // ao abrir a ficha (e ao saír, por se se comentou nela) os seus comentarios quedan lidos
    const marcarLidos = () => { lidos[d.term] = new Date().toISOString(); gardarLidos(); };
    marcarLidos();
    window.addEventListener("pagehide", marcarLidos);
  }
})();
