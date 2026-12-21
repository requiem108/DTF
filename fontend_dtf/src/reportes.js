function definir(id_tabla, nombre_tabla, titulo, campos, registros) {
  const columnas = Object.entries(campos).map(([campo_nombre, titulo]) => {
    const filtro = true
    const control = campo_nombre === 'producto' ? 'texto' : 'number'
    return { campo_nombre, titulo, filtro, control, type: control, ordenable: true }
  })
  const filas = columnas.map(() => ({ type: 'label', componente: null, data: {} }))
  return { titulo, registros, tabla: { id_tabla, nombre_tabla, columnas, filas, data: [], where: [] } }
}

export function definirReportes({ ventas, reposicion }) {
  return [
    definir(41, 'ventas', 'Ventas por producto · noviembre de 2026',
      { producto: 'Producto', unidades: 'Unidades', importe: 'Importe (MXN)' },
      ventas.map(fila => ({ ...fila, importe: Number(fila.importe) }))),
    definir(42, 'stock', 'Por reponer · inventario actual',
      { producto: 'Producto', existencia: 'Existencia', minimo: 'Mínimo', faltante: 'Faltante' },
      reposicion),
  ]
}
