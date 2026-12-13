# Lecciones aprendidas — Thimpson Express

## Documentación
- Dos generaciones de archivos con la misma numeración confunden más que ayudan: una sola numeración canónica.
- Los prompts genéricos de una línea no son ejecutables: deben tener archivos autorizados, pasos, verificación y criterios.
- La trazabilidad debe existir desde el día uno, no como añadido final.

## Proceso
- Actualizar la memoria en el mismo commit que el código, nunca después.
- Partir tareas que crezcan más de 1.5 días.
- Un prompt por sesión para mantener precisión y controlar tokens.

## Técnico
- (Se irá completando conforme avancen las etapas.)

## Estructura documental (v2.2.0)
- Una imagen no es documentación para un agente: si la información vive en un SVG o en un div con
  placeholders ('subtítulo'), no se puede leer, verificar ni versionar. Los diagramas van en Mermaid/ASCII.
- Un prompt sin base de lectura, fronteras ni condiciones de parada produce código que compila y rompe
  supuestos. La precisión se hereda del motor, no se repite en cada archivo.
- Documentar la estructura de carpetas y las reglas de dependencia ANTES de la primera migración evita
  que cada módulo crezca con su propia forma.
- Los NFR sin número no se pueden verificar: 'rápido' y 'escalable' no son criterios de aceptación.
