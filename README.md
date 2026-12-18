# Armarios de red (maqueta)

`dist/armarios.html`: un solo archivo, se abre en Edge sin instalar nada. Los datos de ejemplo son inventados.

- Pasar el ratón por un puerto: info y su cable. Clic: fijarlo.
- Lista: "+" crea carpetas; los armarios se arrastran a ellas (o ⋯ > Carpeta). El punto cambia el color.
- VLAN: se eligen en el desplegable; "+ Nueva VLAN…" la crea y la añade al filtro.
- Al entrar: "Abrir sesión" (.json), "Crear nueva" o "Ver el ejemplo". Queda una copia en el navegador; "Salir" la borra.
- Bandejas de fibra con pares verticales, SM/MM y conector LC/SC/ST. Cada puerto de bandeja admite dos conexiones (delante y detrás).
- Pulsar el logotipo: carga el logotipo desde tu PC; se guarda en el `.json`.
- ☰ pliega la lista de armarios; "Nuevo" crea un armario; abajo, filtro por VLAN.
- Editar: cambiar puertos, conectar, añadir equipos, arrastrarlos por la rejilla, cambiar su alto, deshacer con Ctrl+Z, pegar `show interface status`.
- Guardar / Abrir: un `.json` (puede estar en una carpeta de SharePoint sincronizada).

Regenerar tras tocar `src/` o `img/`: `python3 src/build.py`

Imágenes y nombres de puertos: netbox-community/devicetype-library (CC0). Logos y diseño de equipos son de Cisco.

No subir aquí datos reales de la red.

## Componentes

Con foto (NetBox): C9500, C9300-24/48, C9200-24P, 2960-X 24TS-L, ISR4331, C9800-40, IE-3300, IE-4000, APC ATS AP4421A.
Simulados (puertos dibujados): C9300 NM-4G / NM-8X, FPR-1120, C9800-L-C, Stratix 5410, AT-MCF3000/8LC, IE-3200, IE-3000-8TC, AT-MC101XL, AT-MC1008/SP.
Pendiente: switch Tenable.ot (falta el modelo).

## Novedades

Paneles de fibra 96 (2x4 casillas) y 48 (1x4); conexiones a elementos externos (se guardan en el .json); filas nuevas por abajo; pegatinas con dibujo y tamaño; borrar armarios y carpetas con confirmación.

## Modo Focus, equipos complejos y tipos de conexión
- **Ver en modo Focus** (panel del equipo): muestra solo ese equipo con todos sus cables llegando desde fuera. Clic en una caja de destino para saltar allí. Esc o «Salir de Focus» para volver.
- **Equipo complejo**: añade bocas (conector físico) y puertos (interfaces lógicas) con el nombre que quieras (uno por línea, o rango `Te1/0/1-24`). También hay «Equipo genérico sin foto».
- **Tipos de conexión**: se crean y se asignan por puerto; en Focus se filtran con casillas.
- El json sigue cargando aunque falten los campos nuevos o vengan mal.

## Biblioteca de componentes, módulos NM y editor de puertos

- `src/lib.json` + `src/limg/*.webp`: 200 componentes sacados de los stencils de Visio de Cisco (imágenes WebP embebidas en base64 en el HTML final). Puertos y nombres contrastados con devicetype-library; `st`: `ok` (nº de puertos = yaml), `rev` (revisar), `sin` (sin puertos).
- Buscador en el panel «Añadir equipo»: por modelo, descripción y equivalencias (9300 ↔ 9350).
- Módulo de red (NM) acoplable a la derecha de los switches con ranura (9200, 9300, 9300X, 9350); puertos del módulo con nombre `Te1/1/n`.
- «Editar puertos en la imagen»: mover, redimensionar, añadir, renombrar, quitar y marcar «no usable». Se guarda en `d.pl` (y `d.nm` para el módulo) en el JSON.
- Regenerar: `python3 -I src/build.py`.
