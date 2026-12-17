SELECT categoria, SUM(ventas_centavos) AS ventas,
       SUM(utilidad_centavos) AS utilidad
FROM ventas
WHERE anio = ?
GROUP BY categoria
ORDER BY ventas DESC, categoria;
