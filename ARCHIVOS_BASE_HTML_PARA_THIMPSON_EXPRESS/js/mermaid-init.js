/**
 * Inicialización de Mermaid con la paleta del corpus (navy + ámbar).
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
      primaryColor: "#030f27",
      primaryTextColor: "#ffffff",
      primaryBorderColor: "#fdbe33",
      secondaryColor: "#fdbe33",
      secondaryTextColor: "#030f27",
      secondaryBorderColor: "#e0a31b",
      tertiaryColor: "#f3f6ff",
      tertiaryTextColor: "#030f27",
      lineColor: "#030f27",
      textColor: "#16202e",
      fontSize: "15px"
    }
  });
  // Mermaid 11 auto-runs on load; for safety, run explicitly.
  if (typeof mermaid.run === "function") {
    mermaid.run({ querySelector: ".mermaid" }).catch(function (e) { console.error(e); });
  }
})();
