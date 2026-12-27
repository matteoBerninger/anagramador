# Anagramador (PWA)

Anagramador liviano y elástico de palabras (hasta 25 letras), listo para alojar en **GitHub Pages** e instalar como Progressive Web App (Android, iOS y escritorio).

## Estructura

- `index.html`: Aplicación principal + registro del Service Worker y botón de instalación PWA.
- `manifest.webmanifest`: Manifiesto PWA con rutas relativas para GitHub Pages.
- `sw.js`: Service Worker con estrategia **Network-First** (siempre trae la última versión publicada al abrir con conexión y funciona sin conexión usando el caché).
- `icons/`: Íconos vectoriales y PNG para Android e iOS.
- `.nojekyll`: Desactiva Jekyll para despliegues más rápidos en GitHub Pages.

## Publicar cambios

Cada vez que hagas `git push` a `main`, GitHub Pages despliega la nueva versión y los dispositivos de tus amigos la reciben automáticamente al abrir la app.
