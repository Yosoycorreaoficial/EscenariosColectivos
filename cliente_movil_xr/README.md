# Cliente móvil XR

Esta carpeta reserva la integración del visor móvil descrita en `doc.txt`.

## Componentes previstos

- `index.html`: interfaz y escena A-Frame.
- `sw.js`: caché offline.
- `js/visor-ar.js`: carga y georreferencia de GeoJSON.
- `js/actuadores-somaticos.js`: vibración y señalización acústica.

## Estado

El código de demostración aún no está integrado. Antes de implementarlo se
debe resolver la precisión geoespacial, el consentimiento para acceder a
cámara y ubicación, y alternativas accesibles para usuarios sensibles a estímulos
hápticos o acústicos.
