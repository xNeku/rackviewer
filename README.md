# Armarios de red (maqueta)

`dist/armarios.html`: un solo archivo, se abre en Edge sin instalar nada. Los datos de ejemplo son inventados.

- Pasar el ratón por un puerto: info y su cable. Clic: fijarlo.
- Lista: "+" crea carpetas; los armarios se arrastran a ellas (o ⋯ > Carpeta). El punto cambia el color.
- VLAN: se eligen en el desplegable; "+ Nueva VLAN…" la crea y la añade al filtro.
- "Logo +": carga el logotipo desde tu PC; se guarda en el `.json`.
- ☰ pliega la lista de armarios; "Nuevo" crea un armario; abajo, filtro por VLAN.
- Editar: cambiar puertos, conectar, añadir equipos, arrastrarlos por la rejilla, cambiar su alto, deshacer con Ctrl+Z, pegar `show interface status`.
- Guardar / Abrir: un `.json` (puede estar en una carpeta de SharePoint sincronizada).

Regenerar tras tocar `src/` o `img/`: `python3 src/build.py`

Imágenes y nombres de puertos: netbox-community/devicetype-library (CC0). Logos y diseño de equipos son de Cisco.

No subir aquí datos reales de la red.
