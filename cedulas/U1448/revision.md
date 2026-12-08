# U-1448 · Revisión de planta arquitectónica contra cédula IMSS (8 salas)

Fecha: 8 dic 2026 · Archivos revisados: `A-01 PLANTA ARQUITECTONICA.dwg` + XREF `A-00.dwg`
Inmueble de **un solo nivel (planta baja)** · Construcción 1,197.46 m² · Terreno 1,664.48 m²

## 1. Capacidad: actual vs. solicitada

| Sala | Autorizada (plano) | Solicitada | Área útil | Indicador | Capacidad que da el área | ¿Cumple? |
|---|---|---|---|---|---|---|
| Lactantes A | 19 | **24** | 40.85 m² | 1.70 m²/niño | 24 (24.03) | Sí, justo |
| Lactantes B | 24 | **24** | 41.55 m² | 1.70 | 24 (24.44) | Sí |
| Lactantes C | 27 | **30** | 44.18 m² | 1.35 | 32 | Sí |
| Maternal A | 30 | **30** | 41.53 m² | 1.35 | 30 (30.76) | Sí |
| Maternal B1 | 30 | **36** | 48.78 m² | 1.35 | 36 (36.13) | Sí, justo |
| Maternal B2 | 30 | **36** | 48.93 m² | 1.35 | 36 (36.24) | Sí |
| Maternal C1 | 30 | **36** | 50.78 m² | 1.35 | 37 → tope 36 | Sí |
| Maternal C2 | 26 | **36** | 49.70 m² | 1.35 | 36 (36.81) | Sí |
| **Total** | **216** | **252** | | | **252** | **Sí** |

Salones de usos múltiples:

| SUM | Niños | Área | Requiere (1 m²/niño) | ¿Cumple? |
|---|---|---|---|---|
| Lactantes A y B | 43 → **48** | 52.25 m² | 48 m² | Sí |
| Lactantes C | 27 → **30** | 35.36 m² | 30 m² | Sí |
| Maternales (2 tiempos) | 84 → **102** | 112.53 m² | 102 m² | Sí |

Área de juegos: 256.90 m², requiere 0.9 × 252 = 226.8 m² → **cumple**.

**Conclusión:** la planta actual soporta 252 niños sin mover muros. LA y MB1 quedan al límite: no deben perder ni 0.05 m² en obra (zoclos, muebles fijos, recubrimientos).

## 2. Resultado de la cédula (llenada con 252)

- **Capacidad resultante: 252 lugares**
- **Puntaje: 93.20 / 100**

| Apartado | Puntaje | Máximo |
|---|---|---|
| Salas de atención | 49.00 | 49 |
| SUM | 10.00 | 10 |
| Locales indispensables | 12.00 | 14 |
| Área de juegos | 7.00 | 7 |
| Locales necesarios | 13.97 | 17.55 |
| Modelo MECI | 1.23 | 2.45 |

Locales indispensables: Fomento a la salud 12.00 (req. 12), Cocina 40.86 (req. 24), Lab. leches 9.24 (req. 4.5), Almacén 19.53 (req. 5), Control de esfínteres 24.88 (req. 12), WC infantiles 16 (req. 14), lavabos 20 (req. 14).

## 3. Mejoras propuestas (simuladas en la cédula)

| # | Mejora | Puntos | Acción en plano |
|---|---|---|---|
| 1 | **Recepción y control ≥ 25.2 m²** (0.1 m² × 252) | +1.70 | Hoy no tiene área acotada; estimado ≈ 23 m² (sala de espera + recepción + secretaría 7.97). Acotar el polígono incluyendo el filtro, o recorrer el muro de secretaría ~0.6 m. |
| 2 | **Acotar Patio de servicio y Zona de acceso** | +1.62 aprox. | Existen en planta pero sin área en `TXT - Areas`. Solo agregar el texto de m². |
| 3 | **Sala de lactancia** (MECI) | +1.22 | No existe. Se puede habilitar en ~4 m² (por ejemplo una parte de la Bodega general de 27.48 m², que solo requiere 10 m²). |

Con las tres: **≈ 98 puntos**.

## 4. Cambios en los DWG

Usar `cap252.lsp` en AutoCAD (APPLOAD):

- `CAPA00` en **A-00**: cambia las 11 etiquetas de la capa `TXT - Capacidad` (salas y SUM).
- `CAPA01` en **A-01**: cambia la tabla **CAPACIDAD INSTALADA PROPUESTA** a 252. La tabla "Autorizada" se deja igual (216).

Pendientes a mano (no automatizados):

- **Mobiliario (capa `TXT - Muebles`)**: las cantidades siguen en 216, por ejemplo colchonetas "30 Pza" en MB1, MB2 y MC1 (→ 36), y en el SUM de maternales 84 sillas y 42 mesas (→ 102 y 51).
- Agregar las áreas de patio de servicio, zona de acceso y recepción.

## 5. Datos a verificar (marcados en amarillo en la cédula)

- Municipio, localidad y razón social (no vienen en el plano).
- Tipo de inmueble (puse EXPROFESO).
- Anchos de vano de puertas: puse 0.90 m. El plano tiene bloques PTA 0.90, 0.92, 1.03, 1.20 y 1.22; confirmar sala por sala.
- Área de recepción (estimada en 23.0 m²).
- Módulo WC (0.85) y pasillo de sanitarios (1.20).
- Ventilación mecánica en Lab. de leches, almacén y sanitarios, según las notas del plano.
- Salida de emergencia ≥ 1.20 m y pasillos ≥ 1.20 m (puse SI).
