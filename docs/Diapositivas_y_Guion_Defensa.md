# Estructura de Diapositivas y Guion de Exposición

**Materia:** Taller de Sistemas I  
**Docente:** Ing. Álvaro Jesús Ajhuacho Céspedes  
**Expositor:** Juan José Añaguaya Ticona  
**Duración asignada:** 15 minutos de exposición y 5 minutos de defensa oral  

---

## Distribución de Tiempo Recomendada

| Segmento | Diapositivas | Tiempo Estimado |
| :--- | :---: | :---: |
| Carátula, Problema y Objetivos | 1 – 3 | 02:00 min |
| Arquitectura Técnica y Modelo Matemático | 4 – 6 | 03:30 min |
| Ejercicios Numéricos Resueltos y Gráficos | 7 – 9 | 04:00 min |
| Demostración en Vivo del Software | 10 | 04:00 min |
| Conclusiones y Cierre | 11 | 01:30 min |
| **Total Exposición** | **11 diapositivas** | **15:00 min** |

---

## Contenido por Diapositiva

### Diapositiva 1: Carátula
* **Título:** Aplicaciones de la Inteligencia Artificial en Sistemas Enfocados a la Gestión de Ventas e Inventarios
* **Datos visuales:** Universidad Boliviana de Informática, Taller de Sistemas I, Docente Ing. Álvaro Jesús Ajhuacho Céspedes, Estudiante Juan José Añaguaya Ticona, Fecha 11 de diciembre de 2026.
* **Guion oral:** Saludo formal. Presentación del tema enfocando la integración de aprendizaje automático supervisado sobre un sistema transaccional de ventas e inventarios para comercializadoras de equipos tecnológicos.

---

### Diapositiva 2: Problemática y Justificación
* **Contenido en pantalla:**
  * Gestión tradicional basada en hojas de cálculo estáticas y criterio empírico.
  * Consecuencia directa 1: Quiebres de stock en artículos de alta rotación y pérdida de ventas.
  * Consecuencia directa 2: Sobrestock de mercadería e inmovilización de capital de trabajo.
  * Solución propuesta: Sistema web transaccional con predicción cuantitativa de demanda y cálculo automatizado de reposición.
* **Guion oral:** Explicar de forma breve que el proyecto reemplaza decisiones intuitivas por proyecciones matemáticas medibles a partir del historial diario de facturación.

---

### Diapositiva 3: Objetivos del Proyecto
* **Contenido en pantalla:**
  * **Objetivo General:** Desarrollar un sistema web de gestión de ventas e inventarios con capacidades predictivas, a través de la integración de una arquitectura basada en Python y algoritmos de aprendizaje automático supervisado, para optimizar la reposición de existencias y reducir los quiebres de stock en operaciones comerciales.
  * **Objetivos Específicos:**
    1. Arquitectura de datos y módulos transaccionales en Django.
    2. Modelo de predicción de demanda mediante Scikit-learn.
    3. Cálculo automatizado de Stock de Seguridad y Punto de Reorden.
    4. Validación estadística y operativa con métricas de error.
* **Guion oral:** Leer de manera fluida el objetivo general y resumir los cuatro pilares específicos que estructuran la demostración práctica.

---

### Diapositiva 4: Arquitectura del Sistema y Modelo de Datos
* **Contenido en pantalla:**
  * Stack tecnológico: Python 3.14, Django 6.1, SQLite, Scikit-learn, Pandas, NumPy, Matplotlib y Chart.js.
  * Entidades relacionales: `Producto`, `Venta`, `DetalleVenta`, `MovimientoInventario` y `PrediccionDemanda`.
  * Diagrama de flujo: Venta registrada en interfaz web -> Transacción atómica de stock -> Entrenamiento en `predictor.py` -> Actualización de alertas en el tablero.
* **Guion oral:** Destacar que cada transacción de venta o reposición se ejecuta de forma atómica y dispara inmediatamente el recálculo del modelo de inteligencia artificial.

---

### Diapositiva 5: Modelo Matemático de Regresión Lineal y Validación
* **Contenido en pantalla:**
  * Ecuación de tendencia:
    $$\hat{y} = \beta_0 + \beta_1 x$$
  * Estimadores por mínimos cuadrados ordinarios:
    $$\beta_1 = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^{n} (x_i - \bar{x})^2}, \quad \beta_0 = \bar{y} - \beta_1 \bar{x}$$
  * Métricas de evaluación:
    $$MSE = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2, \quad RMSE = \sqrt{MSE}, \quad R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$$
* **Guion oral:** Explicar qué representa cada variable: $x$ es el índice de los ochenta y cuatro días históricos, $\beta_1$ es el crecimiento diario de la demanda, $RMSE$ expresa el error en unidades físicas por día y $R^2$ mide la proporción de varianza explicada.

---

### Diapositiva 6: Modelos de Control de Inventarios y Reglas de Alerta
* **Contenido en pantalla:**
  * Stock de Seguridad para un nivel de servicio del $95\%$ con $Z = 1.65$:
    $$SS = Z \cdot \sigma_d \cdot \sqrt{L}$$
  * Punto de Reorden:
    $$ROP = (\hat{d} \cdot L) + SS$$
  * Regla de clasificación de alertas:
    * **Óptimo:** Stock mayor a $ROP$.
    * **En Punto de Reorden:** Stock menor o igual a $ROP$ y mayor a $SS$.
    * **Crítico:** Stock menor o igual a $SS$.
* **Guion oral:** Resaltar cómo la salida $\hat{d}$ de la inteligencia artificial alimenta directamente la fórmula del punto de reorden $ROP$, uniendo ciencia de datos con ingeniería de inventarios.

---

### Diapositiva 7: Ejercicio Resuelto 1 — Impresora Térmica `IMP-002`
* **Contenido en pantalla:**
  * Datos históricos de $n = 84$ días: $\bar{x} = 42.5$, $\bar{y} = 8.6667$ unidades por día, $L = 5$ días, $Z = 1.65$, stock actual igual a $44$ unidades.
  * Parámetros de regresión obtenidos:
    $$\beta_1 = \frac{4466.0}{49385.0} = 0.090432, \quad \beta_0 = 8.6667 - 0.090432 \cdot 42.5 = 4.8233$$
    $$\hat{y} = 4.8233 + 0.090432 x$$
  * Validación y proyección a veintiocho días: $R^2 = 0.7611$, $RMSE = 1.2286$ unidades por día, $\hat{d} = 13.7309$ unidades por día.
  * Indicadores de reposición:
    $$SS = 1.65 \cdot 2.5286 \cdot \sqrt{5} = 9.33 \text{ uds}, \quad ROP = 13.7309 \cdot 5 + 9.33 = 77.98 \text{ uds}$$
  * Diagnóstico: Stock actual de $44$ frente a $ROP$ de $77.98$ activa alerta **En Punto de Reorden**.
* **Guion oral:** Recorrer el cálculo paso a paso mostrando cómo un stock de 44 unidades parece suficiente a simple vista, pero el modelo advierte que no cubre los cinco días de entrega ante la tendencia creciente actual.

---

### Diapositiva 8: Ejercicio Resuelto 2 — Terminal POS `TPV-001` y Tabla Comparativa
* **Contenido en pantalla:**
  * `TPV-001` con $L = 6$ días y stock actual de $86$ unidades:
    $$\hat{y} = 3.4636 + 0.054359 x, \quad R^2 = 0.7060, \quad RMSE = 0.8506 \text{ uds}$$
    $$SS = 6.38 \text{ uds}, \quad ROP = 59.29 \text{ uds} \rightarrow \textbf{Estado: Óptimo}$$
  * Resumen de los cinco artículos del catálogo: `CAJ-004` Óptimo, `TPV-001` Óptimo, `IMP-002` En Punto de Reorden, `PAP-005` En Punto de Reorden y `LEC-003` Crítico con $3$ unidades frente a $SS = 5.18$.
* **Guion oral:** Contrastar `TPV-001` en estado óptimo con `LEC-003` en estado crítico, mostrando cómo el sistema prioriza exactamente dónde debe intervenir el encargado de compras.

---

### Diapositiva 9: Evidencia Gráfica de Demanda y Umbrales de Stock
* **Contenido en pantalla:**
  * Insertar `reportes/Grafico_1_Regresion.png` junto con `reportes/Grafico_2_Inventario_ROP.png`.
* **Guion oral:** Señalar en el Gráfico Nro. 1 la línea continua de regresión histórica y la línea punteada de proyección de veintiocho días. Señalar en el Gráfico Nro. 2 las barras de Stock Actual frente a $ROP$ y $SS$ para los cinco productos.

---

### Diapositiva 10: Demostración en Vivo del Software
* **Contenido en pantalla:**
  * Flujo de demostración en `http://127.0.0.1:8000/`.
  * Paso 1: Mostrar el tablero inicial, KPIs y tabla de los cinco productos.
  * Paso 2: Seleccionar `IMP-002` y `TPV-001` en el selector del gráfico para mostrar las curvas y ecuaciones en tiempo real.
  * Paso 3: Registrar una venta rápida sobre `IMP-002` o `TPV-001` y verificar la actualización instantánea de stock, movimiento de almacén y recálculo de Scikit-learn.
  * Paso 4: Registrar un ingreso de mercadería sobre `LEC-003` por cuarenta unidades y mostrar cómo su alerta cambia de **Crítico** a **En Punto de Reorden** o **Óptimo**.
* **Guion oral:** Ejecutar el flujo en el navegador manteniendo la narración clara mientras se muestra el recálculo inmediato sin recargar archivos externos.

---

### Diapositiva 11: Conclusiones y Verificación
* **Contenido en pantalla:**
  * Integración funcional de arquitectura Django relacional con aprendizaje automático supervisado en Scikit-learn.
  * Precisión validada en productos con tendencia marcada: $R^2$ entre $0.7060$ y $0.7611$ y error $RMSE$ entre $0.8506$ y $1.4460$ unidades por día.
  * Automatización completa del cálculo de $SS$ y $ROP$ con clasificación en tiempo real de estados Óptimo, En Punto de Reorden y Crítico.
  * Seis pruebas unitarias y de integración ejecutadas y aprobadas al cien por ciento mediante `manage.py test`.
* **Guion oral:** Cerrar destacando el cumplimiento cuantitativo de cada objetivo específico y quedar atento a las preguntas del tribunal.

---

## Preparación para los 5 Minutos de Defensa Oral

1. **¿Por qué se eligió Regresión Lineal Simple y qué limitación presenta?**  
   Se eligió por su interpretabilidad matemática directa en series con tendencia definida y por su bajo costo computacional al recalcularse tras cada venta. Su limitación principal se observa en productos con demanda plana o mayor dispersión aleatoria, como `CAJ-004` con $R^2 = 0.3882$, donde la recta explica menos varianza y conviene escalar a regresión múltiple con variables de estacionalidad semanal.

2. **¿Qué representa el factor $Z = 1.65$ en el Stock de Seguridad?**  
   Representa el cuantil de la distribución normal estándar asociado a un nivel de servicio del $95\%$, lo cual implica aceptar como máximo una probabilidad del $5\%$ de agotamiento de inventario durante el tiempo de entrega del proveedor.

3. **¿Cómo garantiza el sistema que el stock no quede negativo o desincronizado?**  
   La función transaccional `registrar_venta_rapida` emplea `@transaction.atomic` junto con bloqueo de fila `select_for_update` en Django, valida que el saldo disponible cubra la cantidad solicitada y registra simultáneamente la venta, el detalle, el movimiento de salida y la nueva predicción.

4. **¿Por qué el Punto de Reorden cambia cuando aumenta la demanda diaria?**  
   Porque el $ROP$ depende directamente de la demanda diaria proyectada $\hat{d}$ multiplicada por el tiempo de entrega $L$, de modo que si las ventas recientes aceleran la pendiente $\beta_1$, el sistema eleva automáticamente el umbral de alerta para anticipar la compra.
