
CREATE TABLE IF NOT EXISTS ventas_limpias (
    id_venta INTEGER PRIMARY KEY,
    fecha TEXT,
    id_cliente INTEGER,
    producto TEXT,
    cantidad INTEGER,
    ciudad TEXT,
    estado TEXT,
    categoria TEXT,
    precio_unitario REAL,
    importe_total REAL
);
