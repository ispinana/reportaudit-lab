# Triage de Grype sobre el SBOM original

En el lockfile original Flask era directa. Jinja2 y Werkzeug llegaban a través de Flask. Se actualizaron los tres paquetes y se volvió a escanear. Para los avisos sin un análisis específico de alcanzabilidad se conservó la prioridad indicada por el escáner hasta aplicar la actualización.

| Paquete y alcance | Aviso | Severidad | Primera versión corregida según Grype | Decisión |
|---|---|---|---|---|
| werkzeug 3.0.1 (transitiva) | GHSA-2g68-c3qc-8985 | High | 3.0.3 | Alcanzabilidad sin determinar. Actualizado. |
| werkzeug 3.0.1 (transitiva) | GHSA-q34m-jh98-gwm2 | Medium | 3.0.6 | Alcanzabilidad sin determinar. Actualizado. |
| jinja2 3.1.2 (transitiva) | GHSA-h75v-3vvj-5mfj | Medium | 3.1.4 | Alcanzabilidad sin determinar. Actualizado. |
| jinja2 3.1.2 (transitiva) | GHSA-h5c8-rqwp-cp95 | Medium | 3.1.3 | Ruta descartada en el VEX. Se actualizó igualmente. |
| werkzeug 3.0.1 (transitiva) | GHSA-f9vj-2wh5-fj8j | Medium | 3.0.6 | Alcanzabilidad sin determinar. Actualizado. |
| werkzeug 3.0.1 (transitiva) | GHSA-29vq-49wr-vm6x | Medium | 3.1.6 | Alcanzabilidad sin determinar. Actualizado. |
| werkzeug 3.0.1 (transitiva) | GHSA-hgf8-39gv-g3f2 | Medium | 3.1.4 | Alcanzabilidad sin determinar. Actualizado. |
| jinja2 3.1.2 (transitiva) | GHSA-q2x7-8rv6-6q7h | Medium | 3.1.5 | Alcanzabilidad sin determinar. Actualizado. |
| jinja2 3.1.2 (transitiva) | GHSA-cpwx-vrp4-4pq7 | Medium | 3.1.6 | Alcanzabilidad sin determinar. Actualizado. |
| werkzeug 3.0.1 (transitiva) | GHSA-87hc-h4r5-73f7 | Medium | 3.1.5 | Alcanzabilidad sin determinar. Actualizado. |
| werkzeug 3.0.1 (transitiva) | GHSA-g6x2-hccm-hh4m | Medium | 3.1.9 | Alcanzabilidad sin determinar. Actualizado. |
| jinja2 3.1.2 (transitiva) | GHSA-gmj6-6f8f-6699 | Medium | 3.1.5 | Alcanzabilidad sin determinar. Actualizado. |
| flask 3.0.0 (directa) | GHSA-68rp-wp8r-4726 | Low | 3.1.3 | Alcanzabilidad sin determinar. Actualizado. |
