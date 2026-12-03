# Expediente de evidencias · ReportAudit

Estado local del Laboratorio 1, 3 de diciembre de 2026. Los controles externos descritos quedan pendientes de ejecución. Las referencias siguen las doce filas de la parte T del enunciado.

| Nº | Requisito | Evidencia disponible y comprobación | Pendiente |
|---|---|---|---|
| 1 | Vulnerabilidades conocidas al publicar | Revisar matches en [Grype](../evidencias/grype-despues.json) y el [VEX](../evidencias/reportaudit.openvex.json). | Ejecución de CI en el commit publicado. |
| 2 | Configuración segura por defecto | Inspeccionar el cargador en el [módulo](../../app/reporte_auditoria.py) y su [prueba](../evidencias/pruebas.txt). | Revisión de hotspots. |
| 3 | Protección de credenciales | Comparar [original](../evidencias/gitleaks-base.json) con [corregido](../evidencias/gitleaks-reportaudit-lab.json). | Revocación, historial y push protection. |
| 4 | Inventario de componentes | Abrir components del [SBOM corregido](../evidencias/sbom-despues.cyclonedx.json). | Vinculación firmada a una versión. |
| 5 | Actualizaciones de seguridad | Comparar [triage](../evidencias/triage.md), [lockfile](../../requirements.txt) y [pip-audit final](../evidencias/pip-audit-despues.json). | PR de Dependabot fusionado y puerta obligatoria. |
| 6 | Pruebas y revisiones periódicas | Examinar eventos y jobs del [pipeline](../../.github/workflows/cadena-suministro.yml) y la programación de [Scorecard](../../.github/workflows/scorecard.yml). | Ejecuciones remotas y puntuación. |
| 7 | Información sobre correcciones | La [bitácora](../lab1-bitacora.md) documenta las cinco correcciones. | Aviso privado del simulacro. |
| 8 | Divulgación coordinada | Consultar los plazos en la [política](../../SECURITY.md). | Canal privado habilitado. |
| 9 | Contacto de seguridad | La [política](../../SECURITY.md) identifica dónde comunicar un hallazgo. | Recepción de un informe por el canal. |
| 10 | Distribución verificable | Revisar los pasos de atestación del [workflow de publicación](../../.github/workflows/publicar-version.yml). | Paquete publicado y verificaciones positiva y negativa. |
| 11 | Período de soporte | Consultar la tabla Supported versions en la [política](../../SECURITY.md). | Publicación de la política junto al software. |
| 12 | Trazabilidad por revisión | La [plantilla de PR](../../.github/PULL_REQUEST_TEMPLATE.md) recoge issue, riesgos, pruebas y revisión. | Milestone, issues y doce PR aprobados. |
