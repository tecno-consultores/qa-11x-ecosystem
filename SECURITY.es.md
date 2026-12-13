<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Política de Seguridad (`SECURITY.es.md`) — `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](SECURITY.md) · **Español (Espejo 1:1)**

## Alcance y Postura de Seguridad

`qa-11x-ecosystem` es un repositorio estrictamente de **documentación y gobernanza (`DOCS_ONLY`)** con cero código de aplicación en tiempo de ejecución, cero credenciales y cero automatización de despliegues.

- **Soberanía Local (`QA-GIT-GATE-01`):** Ningún workflow de CI puede ejecutar despliegues, publicación de paquetes ni `git push` automático.
- **Cero Secretos (`SEC-06`):** Nunca se deben registrar tokens reales, claves de firma, rutas locales sensibles ni datos de clientes en este repositorio.
- **Integridad de Cadena de Suministro:** Todos los canales de distribución documentados en [README.es.md](README.es.md) exigen pines criptográficos (`@sha256:` / SHA-40) o sumas de verificación (`SHA256SUMS`); los instaladores remotos `curl | bash` están prohibidos permanentemente.

## Reporte de Vulnerabilidades

Si detectas una vulnerabilidad que afecte contratos cross-repo o cualquier repositorio de la suite QA-11X, repórtala de forma privada mediante GitHub Security Advisories en el repositorio `tecno-consultores/*` afectado o contactando directamente a los mantenedores sin publicar detalles explotables en un issue público.
