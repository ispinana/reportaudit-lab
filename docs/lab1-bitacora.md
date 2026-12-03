# ReportAudit · Bitácora del Laboratorio 1

Isabel S. Piñana Alonso
https://github.com/ispinana/reportaudit-lab

**Alcance.** Auditoría local del ZIP docente en Ubuntu 24.04 (WSL2), Python 3.12.3. La cuenta de GitHub consultada fue Belshu. No hay repositorio remoto, revisión en pareja ni versión publicada acreditados por este expediente.

## Auditoría manual y matriz de detección

Las líneas corresponden al módulo original `app/reporte_auditoria.py`. «—» indica que el escaneo ejecutado no produjo una alerta para esa fila. SonarQube (IDE, Connected Mode y Cloud) y CodeQL quedan sin medir.

| Hallazgo y línea | Entrada y destino | Impacto y corrección aplicada | Semgrep | Gitleaks con regla propia |
|---|---|---|---|---|
| H1 · SQL, 41–42 | El parámetro HTTP cliente pasaba desde servicio.py al texto de la consulta SQLite. | Un nombre con apóstrofo rompía la consulta y la concatenación comprometía el aislamiento entre clientes. SQLite ahora recibe el nombre como parámetro. | — | No aplica |
| H2 · Conversión, 50–51 | El parámetro HTTP archivo se concatenaba en una orden del sistema. | El proceso podía ejecutar operaciones con los permisos del servicio. Se valida el nombre completo, se limita al directorio reportes y se llama al ejecutable con argumentos separados. | — | No aplica |
| H3 · Configuración, 33 | El archivo YAML local llegaba a un cargador capaz de construir objetos. | Una configuración manipulada podía alterar la ejecución. Se usa safe_load y se comprobó el rechazo de una etiqueta desconocida. | avoid-pyyaml-load | No aplica |
| H4 · Contraseñas, 57 | La contraseña entraba en MD5 sin sal. | La filtración de hashes facilitaría probar contraseñas fuera de línea. Se usa PBKDF2-HMAC-SHA256 con 600 000 iteraciones y sal aleatoria de 16 bytes. Los hashes previos necesitarían migración si existieran usuarios reales. | insecure-hash-algorithm-md5 y md5-used-as-password | No aplica |
| H5 · API, 21 | Una clave literal vivía en el módulo y un prefijo llegaba al registro. | Acceso indebido al proveedor de notificaciones. La clave se obtiene del entorno y el registro solo indica si está configurada. | — | Detectada |
| H6 · SMTP, 22 | La contraseña estaba escrita en el código distribuido. | Quien recibiese una copia podría intentar usar la cuenta de correo. El servicio ahora la lee del entorno. | — | Detectada |

La revocación de las dos credenciales originales requiere acceso a sus proveedores. Sigue sin verificarse. Los escaneos de Gitleaks comparan dos árboles de archivos; el ZIP docente carece de historial Git.

## Inventario y mediciones

| Medida local | Original | Corregido |
|---|---:|---:|
| Semgrep, alertas en app con p/python y p/secrets | 3 | 0 |
| Gitleaks, hallazgos en app con la regla del proyecto | 2 | 0 |
| Grype, coincidencias sobre SBOM | 13 | 0 |
| Trivy, vulnerabilidades de dependencias | 13 | 0 |
| Trivy, secretos | 0 | 0 |
| pip-audit, avisos por dependencia en Ubuntu | 25 | 0 |

Flask y PyYAML son las dos dependencias directas. Los dos inventarios CycloneDX incluyen nueve paquetes Python, entre ellos Jinja2 y Werkzeug, que llegan a través de Flask. Colorama solo se instala en Windows, por lo que el inventario del lockfile y la auditoría ejecutada en Ubuntu tienen alcances distintos. El inventario final también incluye las acciones de GitHub descritas en los workflows y los manifiestos que Syft leyó. Las cifras se refieren a las bases de avisos disponibles en esta ejecución.

[Inventario original](evidencias/sbom.cyclonedx.json) · [Inventario corregido](evidencias/sbom-despues.cyclonedx.json) · [Triage por aviso](evidencias/triage.md) · [VEX](evidencias/reportaudit.openvex.json) · [Pruebas funcionales](evidencias/pruebas.txt)

## Controles y evidencias externas (O–T)

- **O · Secretos.** Gitleaks 8.30.1 se verificó mediante SHA-256. La regla del proyecto detectó ambas asignaciones originales. Los informes solo muestran valores censurados. No hay evidencia de rotación ni de un escaneo de commits históricos.
- **P · Controles en PR.** El workflow define SonarQube, CodeQL, pip-audit y Gitleaks. El lockfile original y el corregido se auditaron localmente. La protección de main, push protection, alertas de Dependabot y el PR de prueba en rojo siguen sin verificar.
- **Q · Divulgación.** SECURITY.md recoge soporte, canal previsto y plazos. La activación del canal y el simulacro con un investigador quedan pendientes.
- **R · Publicación.** El workflow de etiquetas prepara paquete, SBOM, huellas y atestaciones. Faltan release real, atestaciones emitidas y comprobación desde un cliente.
- **S · Scorecard.** Se incluye el workflow. La puntuación requiere un análisis del repositorio publicado.
- **T · Expediente.** Las doce comprobaciones distinguen archivos comprobables y evidencias pendientes. [Abrir expediente](cra/expediente-evidencias.md)

## Preguntas de comprobación

1. Windows aloja el escritorio y el ZIP. Ubuntu ejecuta Python y los escáneres con las herramientas de Linux que asume la guía. GitHub alojaría el repositorio, los PR y los runners. En esta ejecución WSL accedió a la copia de trabajo en el volumen de Windows.
2. Flask figura en requirements.in por decisión del proyecto. Jinja2 aparece en el SBOM y en el lockfile con «via flask». Si cambia Flask puede cambiar también la versión resuelta de Jinja2.
3. Un source introduce un dato y un sink lo usa en una operación sensible. El parámetro cliente entra por /reportes y termina en la llamada a SQLite. El módulo corregido entrega la instrucción y el valor por separado.
4. El apóstrofo del cliente cerraba la cadena que el código construía a mano. Un error aislado no demostraría su causa; la concatenación observada explica por qué el dato podía modificar la sintaxis SQL. La prueba corregida devuelve su único reporte, de 700.
5. El hook da respuesta antes de confirmar cambios. Vive en cada copia local. Un control obligatorio en GitHub también revisaría cambios enviados desde otras copias.
6. Semgrep marcó YAML y MD5, Gitleaks identificó dos secretos con una regla específica y Trivy no señaló ninguno. Cada herramienta busca señales distintas. Falta una ejecución de SonarQube y CodeQL para compararlos.
7. Corregir una consulta no cambia las versiones instaladas. Actualizar una dependencia tampoco reescribe la consulta propia. Dependabot y CodeQL observan objetos distintos; aquí no se comprobó el cierre remoto de alertas.
8. Eliminar un literal evita nuevas exposiciones en el árbol actual. Revocar el valor anterior, desplegar el sustituto y comprobar usos indebidos son tareas separadas.
9. El VEX identifica el aviso, producto, estado y motivo. Para el aviso del filtro xmlattr, las rutas inspeccionadas devuelven JSON y no invocan ese filtro. La decisión se limita al código inspeccionado y la actualización de Jinja2 se aplicó igualmente.
10. El instalador compara el SHA-256 del archivo con el publicado antes de extraer el binario. Un compromiso del canal que distribuye ambos podría producir una coincidencia válida para contenido alterado.
11. Un escaneo del directorio lee el estado actual. Un escaneo de Git también inspecciona revisiones antiguas. Aquí solo pudimos verificar los directorios. La revocación en el proveedor invalida un valor expuesto.
12. El primer lockfile generó avisos. Introducir la puerta obligatoria después de actualizarlo permite bloquear regresiones desde una base limpia. El antes y el después locales ilustran ese cambio.
13. Dependabot avisa sobre dependencias del repositorio y puede proponer actualizaciones. El job de pip-audit evalúa el lockfile del PR y su resultado puede impedir la fusión si la regla de rama lo exige.
14. La verificación de procedencia vincula el digest del paquete con una atestación firmada y la identidad esperada del repositorio. Un fichero de huellas distribuido junto a un paquete alterado puede sustituirse a la vez. Ninguna comprobación acredita por sí sola la seguridad del código.
15. El canal privado limita la exposición mientras se prepara la corrección. SECURITY.md indica dónde informar y cuándo esperar respuesta. Su existencia local no acredita que el canal esté habilitado.
16. Un cero en Maintained puede reflejar la corta vida y la poca actividad de un repositorio docente. Debe interpretarse junto con el período de observación y la actividad real. No se obtuvo una puntuación propia.
17. El expediente ya contiene inventarios, análisis antes/después y pruebas del servicio. Siguen pendientes la revisión independiente y la procedencia firmada. En B5 se propusieron informes SAST/SCA, SBOM por versión, logs del Quality Gate y PR de actualización. Aquí existen los informes de Semgrep, Grype y Trivy y dos SBOM locales. Para acreditar aquel Quality Gate y la entrega de una actualización revisada faltan el log de CI, el PR aprobado y el SBOM vinculado a una release.


### Prueba del hook de commit

En un repositorio temporal se prepararon los archivos originales y se intentó confirmar el cambio con el hook instalado. Semgrep rechazó el commit. Después de sustituir el módulo por la versión corregida, el mismo hook pasó sobre todos los archivos. Se conserva la salida textual de las dos ejecuciones. [Bloqueo original](evidencias/hook-antes.txt) · [Resultado corregido](evidencias/hook-despues.txt)

El análisis remoto de SonarQube requiere configurar SONAR_ORGANIZATION y SONAR_PROJECT_KEY como variables del repositorio, además de SONAR_TOKEN en los almacenes de secretos de Actions y Dependabot.
## Parte N — Medición tras la corrección

Commit analizado: c2e976ce793bc171bdc8bc33546dd355f7b90f5f

| Medida | ZIP docente original | Versión corregida |
|---|---:|---:|
| Paquetes Python en el SBOM de Syft | 9 | 8 |
| Hallazgos de Grype sobre el SBOM | 13 | 0 |
| Vulnerabilidades detectadas por Trivy | 13 | 0 |
| Secretos detectados por Trivy | 0 | 0 |

Grype y Trivy dejaron de señalar las 13 vulnerabilidades observadas en el original.
Trivy tampoco detectó las dos credenciales originales que sí identificó Gitleaks
con la regla del proyecto. Por eso el cero de Trivy, por sí solo, no acredita
la ausencia de secretos.
