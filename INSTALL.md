# Blue Ocean v2.0 — Grand Line Edition

## Instalación en Windows / VS Code

El ZIP contiene el proyecto completo **sin** `.git`, `.vscode`, cachés ni credenciales. Extrae su contenido y cópialo dentro de la carpeta local `friebrownie`, no dentro de una segunda carpeta del mismo nombre. Acepta reemplazar los archivos. Conserva tu `.git` local y la rama `feature/blue-ocean-v2`.

Antes de copiar, comprueba `git status` y conserva cualquier cambio propio no guardado. Si ya creaste los archivos vacíos de v2, estos se reemplazarán. Después de copiar:

```powershell
python -m pip install -r requirements.txt
python scripts/update_all.py --offline
git status --short
```

Abre README.md y presiona Ctrl+Shift+V. El modo offline conserva las estadísticas y contribuciones reales que venían en el RAR, sin inventar datos ni solicitar tokens. Las tres animaciones se muestran como GIF y tienen versiones SVG editables. El perfil de visitas usa un servicio externo y puede no mostrarse durante la vista previa offline.

## Publicación

En la rama de desarrollo:

```powershell
git add .
git diff --cached --name-only
git commit -m "feat: release Blue Ocean v2 Grand Line Edition"
git switch main
git pull --ff-only origin main
git merge feature/blue-ocean-v2
git push origin main
```

Si aparece un conflicto durante el merge, no fuerces el push ni descartes cambios: resuélvelo antes de continuar. La automatización de v1 puede haber actualizado imágenes mientras se desarrollaba v2. Verifica GitHub Actions, el workflow Update Friebrownie Profile y el README público. Después de un commit automático, sincroniza con `git pull --ff-only origin main` antes de editar de nuevo. El calendario se autentica con el token integrado de Actions; no se necesita PAT adicional para el flujo que funcionó en v1. Las consultas REST públicas son anónimas; si el límite de API llega a ser insuficiente, se puede configurar un token de solo lectura mediante la variable de entorno PROFILE_REST_TOKEN (no guardarlo en código).

## Personalización

Edita `config/profile.json`. En `favorites`, agrega títulos reales en `games`, `anime`, `characters`, `artists` y, opcionalmente, `genres`. Las listas vacías son intencionales. One Piece se conserva como tema confirmado. Los artistas se muestran como alternativa si no hay una canción de Spotify; los géneros se reservan como configuración personal. `encebollado.counter` empieza en cero desde esta versión; no representa el consumo histórico.

```powershell
python scripts/add_encebollado.py 1
python scripts/update_all.py --offline
```

El primer comando suma un plato registrado. También puedes editar el contador manualmente. No se permiten resultados negativos. Publica el JSON y las imágenes si quieres que se vean los cambios. Los logros son propios del perfil; los objetivos de contribuciones y rachas se evalúan sobre los últimos 365 días, no sobre toda la vida de la cuenta.

## Spotify (opcional, requiere autorización)

Activarlo hará públicos el título, artista, álbum, portada y estado de reproducción obtenidos en la última actualización, además de registrar los cambios en el historial Git público. No actives la integración si prefieres que tus escuchas sean privadas. No es un reproductor de audio ni un indicador en tiempo real. El código funciona sin Spotify, mostrando una tarjeta de estado.

1. Abre https://developer.spotify.com/dashboard y crea una aplicación Web API si tu cuenta cumple las condiciones de Spotify. Registra exactamente `http://127.0.0.1:8765/callback` como Redirect URI.
2. Ejecuta `python scripts/authorize_spotify.py` localmente. Introduce el Client ID y el Client Secret cuando se soliciten. Autoriza en el navegador. El programa solicita solo `user-read-currently-playing` y `user-read-recently-played`.
3. En GitHub, repositorio `friebrownie/friebrownie`, Settings > Secrets and variables > Actions, crea los tres Repository secrets: `SPOTIFY_CLIENT_ID`, `SPOTIFY_CLIENT_SECRET`, `SPOTIFY_REFRESH_TOKEN`. El último se obtiene del programa local. No pegues ningún secreto en un chat, captura, README o archivo del repositorio.
4. En Variables, crea `SPOTIFY_ENABLED` con valor `true`. Después abre Actions > Refresh Spotify Card > Run workflow (rama main).
5. Si deseas desactivarlo, cambia la variable a `false` o elimínala y revoca el acceso desde Spotify. Ejecuta el workflow principal para retirar el último snapshot del README. Los datos ya publicados en el historial Git no se borran automáticamente.

El workflow musical se programa cada 30 minutos, y el principal cada día a las 06:00 de Ecuador continental. Los horarios pueden sufrir retrasos y la caché de GitHub puede servir una imagen antigua. Si el token caduca o Spotify cambia sus requisitos, repite la autorización y actualiza el secreto. Algunas cuentas o aplicaciones pueden no tener acceso a esos endpoints. La integración no se ha probado con una cuenta Spotify real en el entorno de preparación.

## Notas de mantenimiento

- `scripts/update_all.py` genera todas las tarjetas y comprueba los SVG. Sin `--offline`, consulta la API pública y, si hay token, GraphQL. Sin token conserva el calendario anterior; no ejecutarlo con credenciales en un equipo compartido.
- `actions/checkout@v5` y `actions/setup-python@v6` usan Node.js 24. El workflow principal usa una única cola de publicación compartida con Spotify. El workflow de serpiente permite generar un artefacto de vista previa; la actualización normal ya regenera la serpiente automáticamente.
- El contador de visitas Komarev mide solicitudes aproximadas, no visitantes únicos; depende de disponibilidad y caché de un tercero. No se inventa ni se fija su valor.
- Se conservaron las referencias y el avatar originales del usuario, y las tarjetas no incluyen su nombre completo. Los repositorios académicos y el historial antiguo pueden seguir exponiendo datos previos; esta actualización no los reescribe.
- Los logotipos provienen de Simple Icons. Los símbolos alternativos y gráficos pixelados se generan localmente.
