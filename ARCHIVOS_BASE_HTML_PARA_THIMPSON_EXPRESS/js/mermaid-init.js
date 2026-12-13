/**
 * Inicialización de Mermaid con la paleta del corpus (navy + ámbar).
 * Se carga solo en los documentos que contienen diagramas.
 */
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";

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
