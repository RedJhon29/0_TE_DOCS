/**
 * Inicialización de Mermaid con la paleta del corpus
 * (azul marino #000a2d + azul #3589f1, igual que la plantilla financiera).
 * Usa la build UMD local (js/mermaid.min.js) para funcionar sin conexión.
 */
(function () {
  if (typeof mermaid === "undefined") return;
  mermaid.initialize({
    startOnLoad: true,
    securityLevel: "loose",
    theme: "base",
    fontFamily: "Poppins, 'Segoe UI', system-ui, sans-serif",
    themeVariables: {
      background: "#ffffff",
      primaryColor: "#eaf2fe",
      primaryTextColor: "#000a2d",
      primaryBorderColor: "#3589f1",
      secondaryColor: "#fff4e6",
      secondaryTextColor: "#000a2d",
      secondaryBorderColor: "#ff872d",
      tertiaryColor: "#f7f9fc",
      tertiaryTextColor: "#000a2d",
      lineColor: "#3589f1",
      textColor: "#33415a",
      fontSize: "15px"
    }
  });
  // Mermaid 11 auto-runs on load; for safety, run explicitly.
  if (typeof mermaid.run === "function") {
    mermaid.run({ querySelector: ".mermaid" }).catch(function (e) { console.error(e); });
  }
})();
