const muestra = [
  // Producto, unidades vendidas, precio histórico, existencia y mínimo
  ['Café de altura', 40, 120, 4, 12],
  ['Miel de azahar', 24, 150, 15, 10],
  ['Chocolate 70 %', 32, 90, 3, 10],
  ['Té verde', 18, 110, 6, 8],
  ['Granola', 15, 100, 10, 10],
  ['Cacao', 12, 100, 18, 8],
  ['Canela', 10, 80, 9, 5],
  ['Vainilla', 5, 120, 7, 4],
]

function definir(id_tabla, nombre_tabla, titulo, campos, registros) {
  const columnas = Object.entries(campos).map(([campo_nombre, titulo]) => {
    const filtro = true
    const control = campo_nombre === 'producto' ? 'texto' : 'number'
    return { campo_nombre, titulo, filtro, control, type: control, ordenable: true }
  })
  const filas = columnas.map(() => ({ type: 'label', componente: null, data: {} }))
  return { titulo, registros, tabla: { id_tabla, nombre_tabla, columnas, filas, data: [], where: [] } }
}

export const ejemplos = [
  definir(41, 'ventas', 'Ventas por producto · noviembre de 2026',
    { producto: 'Producto', unidades: 'Unidades', importe: 'Importe (MXN)' },
    muestra.map(([producto, unidades, precio]) => ({ producto, unidades, importe: unidades * precio }))),
  definir(42, 'stock', 'Por reponer · inventario actual',
    { producto: 'Producto', existencia: 'Existencia', minimo: 'Mínimo', faltante: 'Faltante' },
    muestra.filter(([, , , existencia, minimo]) => existencia < minimo)
      .map(([producto, , , existencia, minimo]) => ({ producto, existencia, minimo, faltante: minimo - existencia }))),
]
