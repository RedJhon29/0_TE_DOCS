# Mapa de contexto — Thimpson Express

## Repositorios
1. `1-ThimpsonExpressDB` — base de datos y migraciones.
2. `2-ThimpsonExpressAPI` — API REST core.
3. `3-ThimpsonExpressPanelAdministrativo` — panel administrativo.
4. `4-ThimpsonExpressAppWeb` — web pública.
5. `5-ThimpsonExpressAppCliente` — app cliente (RN).
6. `6-ThimpsonExpressAppConductor` — app conductor (RN).
7. `7-ThimpsonExpressAppNegocios` — app negocios (RN).
8. `8-ThimpsonExpressPanelNegocios` — panel de negocios.

## Plataformas
- P1 Base de datos · P2 API · P3 Panel admin · P4 Web pública (incluye subastas)
- P5 App cliente · P6 App conductor · P7 App negocios · P8 Panel negocios.

## Documentos de referencia clave
- `R11_Blueprint_Ingenieria_Extensibilidad.html` — estructura, capas, puntos de extensión, NFR, playbook post-v1.
- `R06_Playbook_Prompts.html` — anatomía de 14 bloques y 6 plantillas ejecutables.
- `R00_Mapa_Mental_Ecosistema.html` — vista de conjunto (Mermaid + ASCII).
- `R01` trazabilidad · `R02` API · `R03` datos · `R04` ADRs · `R08` runbooks · `R09` roadmap.

## Dependencias críticas
- E01 → E02 → E03 → (E04, E08, E12).
- E17 (asignación) depende de E01, E03, E13.
- E18 (tiempo real) depende de E03, E17.
- E23 (lanzamiento) depende de E04, E05, E09, E10, E13, E17, E21, E22.
