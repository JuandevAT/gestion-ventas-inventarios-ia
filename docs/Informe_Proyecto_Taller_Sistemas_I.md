```{=openxml}
<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="240"/></w:pPr><w:r><w:rPr><w:b/><w:sz w:val="32"/><w:szCs w:val="32"/></w:rPr><w:t>UNIVERSIDAD BOLIVIANA DE INFORMÁTICA</w:t></w:r></w:p>
<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="720"/></w:pPr><w:r><w:rPr><w:b/><w:sz w:val="26"/><w:szCs w:val="26"/></w:rPr><w:t>CARRERA DE INGENIERÍA DE SISTEMAS</w:t></w:r></w:p>
<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="960"/></w:pPr><w:r><w:rPr><w:b/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t>APLICACIONES DE LA INTELIGENCIA ARTIFICIAL EN SISTEMAS ENFOCADOS A LA GESTIÓN DE VENTAS E INVENTARIOS</w:t></w:r></w:p>
<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="1440"/></w:pPr><w:r><w:rPr><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>Proyecto Final de Materia: Taller de Sistemas I</w:t></w:r></w:p>
<w:p><w:pPr><w:jc w:val="left"/><w:ind w:left="1440"/><w:spacing w:after="160"/></w:pPr><w:r><w:rPr><w:b/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>Materia: </w:t></w:r><w:r><w:rPr><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>Taller de Sistemas I</w:t></w:r></w:p>
<w:p><w:pPr><w:jc w:val="left"/><w:ind w:left="1440"/><w:spacing w:after="160"/></w:pPr><w:r><w:rPr><w:b/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>Docente: </w:t></w:r><w:r><w:rPr><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>Ing. Álvaro Jesús Ajhuacho Céspedes</w:t></w:r></w:p>
<w:p><w:pPr><w:jc w:val="left"/><w:ind w:left="1440"/><w:spacing w:after="160"/></w:pPr><w:r><w:rPr><w:b/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>Estudiante: </w:t></w:r><w:r><w:rPr><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>Juan José Añaguaya Ticona</w:t></w:r></w:p>
<w:p><w:pPr><w:jc w:val="left"/><w:ind w:left="1440"/><w:spacing w:after="1440"/></w:pPr><w:r><w:rPr><w:b/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>Fecha de entrega: </w:t></w:r><w:r><w:rPr><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>11 de diciembre de 2026</w:t></w:r></w:p>
<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>La Paz — Bolivia</w:t></w:r></w:p>
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Introducción.-

La administración eficiente de las operaciones comerciales y el control de existencias representan factores determinantes para la rentabilidad y continuidad operativa de cualquier empresa comercializadora. En numerosos comercios locales, el registro de ventas y la reposición de mercadería continúan realizándose mediante hojas de cálculo estáticas o estimaciones empíricas basadas únicamente en la intuición del operador. Esta carencia de análisis predictivo provoca dos escenarios perjudiciales para la organización: el desabastecimiento de productos de alta rotación, que deriva en pérdida directa de ventas e insatisfacción del cliente, y la sobreacumulación de inventario de baja salida, que inmoviliza el capital de trabajo y genera costos innecesarios de almacenamiento.

Frente a esta problemática, la integración de técnicas de inteligencia artificial dentro de los sistemas de información transaccionales permite transformar los datos históricos de facturación en proyecciones cuantitativas precisas. Mediante algoritmos de aprendizaje automático supervisado, es posible identificar patrones de comportamiento en la demanda y anticipar las necesidades reales de abastecimiento con un margen de error medible. El presente proyecto desarrolla e implementa un sistema web de gestión de ventas e inventarios potenciado por un módulo de predicción de demanda basado en regresión lineal, diseñado para automatizar el cálculo de niveles óptimos de reposición y respaldar la toma de decisiones comerciales con fundamento matemático.

# I. Objetivos.-

## 1.1. Objetivo General.-

Desarrollar un sistema web de gestión de ventas e inventarios con capacidades predictivas, a través de la integración de una arquitectura basada en Python y algoritmos de aprendizaje automático supervisado, para optimizar la reposición de existencias y reducir los quiebres de stock en operaciones comerciales.

## 1.2. Objetivos Específicos.-

- Diseñar la arquitectura de datos y los módulos transaccionales del sistema comercial, por medio del modelado relacional y el framework Django, para garantizar el registro íntegro de productos, movimientos de almacén y transacciones de venta.
- Implementar un modelo matemático de predicción de demanda, a través del procesamiento de series históricas de ventas con la librería Scikit-learn, para estimar el consumo futuro de cada artículo con base en tendencias cuantitativas.
- Determinar los indicadores de control de inventario y alertas tempranas de abastecimiento, mediante el cálculo automatizado del punto de reorden y el stock de seguridad a partir de las proyecciones obtenidas, para evitar tanto el desabastecimiento como el exceso de mercadería.
- Validar el desempeño predictivo y operativo de la aplicación, por medio de pruebas con datos históricos simulados y el análisis de métricas de error estadístico, para comprobar la precisión y viabilidad técnica de la solución propuesta.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# II. Fundamento Teórico.-

## 2.1. Sistemas Transaccionales y Arquitectura Web en Django.-

Un sistema transaccional de ventas e inventarios tiene como función principal registrar cada operación comercial de forma consistente, auditable y en tiempo real. Cuando un artículo sale de almacén por una venta o ingresa por una orden de compra, el software debe actualizar las existencias y conservar el historial del movimiento sin dejar saldos negativos ni registros huérfanos. Para lograr este comportamiento, los sistemas web modernos emplean transacciones atómicas en base de datos, de modo que si ocurre un fallo durante el registro de la factura o del detalle de artículos, toda la operación se revierte automáticamente.

En el desarrollo de aplicaciones en Python, el framework Django implementa el patrón arquitectónico Modelo Vista Plantilla. El modelo define las entidades y relaciones sobre la base de datos mediante mapeo objeto relacional, las vistas reciben las solicitudes del navegador y coordinan la lógica de negocio, y las plantillas renderizan las interfaces HTML dinámicas. Sobre esta estructura se integra un módulo estadístico encargado de consultar el historial acumulado de salidas y recalcular los umbrales de abastecimiento cada vez que cambia el inventario.

![Diagrama Nro. 1. Arquitectura de Tres Capas del Sistema Comercial con Módulo Predictivo](/home/juan/Documentos/ubi/5semestre/taller de sistemas/Proyecto/reportes/diagrama_arquitectura.png){width=92%}

**Interpretación literal:** El Diagrama Nro. 1 muestra la separación de responsabilidades en tres niveles, donde la capa web envía las operaciones al módulo transaccional, este actualiza los datos en SQLite y dispara inmediatamente el recálculo en el motor predictivo basado en Scikit-learn.

## 2.2. Modelado Relacional de Datos Comerciales.-

La consistencia del módulo de predicción depende directamente de la calidad con que se almacenan las transacciones diarias. Si los datos de venta se guardan únicamente como totales mensuales o saldos sobrescritos, resulta imposible construir series temporales diarias para entrenar un modelo matemático. Por esta razón, la estructura relacional del sistema separa el catálogo de productos, las cabeceras de venta, las líneas de detalle, el kardex de almacén y el historial de predicciones generadas.

| Entidad Relacional | Clave y Relaciones | Atributos Principales y Propósito Técnico |
| :--- | :--- | :--- |
| `Producto` | Clave primaria `id`, código único `sku` | Nombre, categoría, precio unitario, `stock_actual`, tiempo de entrega `lead_time_dias` y factor de servicio `nivel_servicio_z`. |
| `Venta` | Clave primaria `id`, código único `codigo` | Fecha exacta de emisión, nombre del cliente, monto total calculado y observación operativa. |
| `DetalleVenta` | Clave foránea hacia `Venta` y `Producto` | Cantidad vendida, precio unitario aplicado y subtotal de la línea, con protección referencial `PROTECT` para no perder historial contable. |
| `MovimientoInventario` | Clave foránea hacia `Producto` | Tipo de movimiento `ENTRADA`, `SALIDA` o `AJUSTE`, cantidad, `stock_anterior`, `stock_nuevo`, motivo y fecha. |
| `PrediccionDemanda` | Clave foránea hacia `Producto` | Parámetros $\beta_0$, $\beta_1$, métricas $MSE$, $RMSE$, $R^2$, demanda proyectada $\hat{d}$, desviación $\sigma_d$, indicadores $SS$ y $ROP$ y estado de alerta. |

**Interpretación literal:** La tabla anterior resume las cinco entidades diseñadas en Django ORM, evidenciando cómo las claves foráneas vinculan cada venta con su respectivo movimiento de salida en almacén y con los cálculos matemáticos posteriores.

## 2.3. Aprendizaje Automático Supervisado y Regresión Lineal Simple.-

El aprendizaje automático supervisado utiliza conjuntos de datos históricos compuestos por variables de entrada y valores reales conocidos para ajustar una función capaz de estimar resultados futuros. En la gestión de inventarios, la demanda diaria de un producto constituye una variable numérica continua, por lo que corresponde aplicar algoritmos de regresión.

El modelo de regresión lineal simple aproxima la relación entre el índice temporal diario $x$ y la cantidad de unidades demandadas $\hat{y}$ mediante la ecuación de una recta:

$$\hat{y} = \beta_0 + \beta_1 x$$

En esta formulación, $\hat{y}$ representa la demanda estimada de unidades para el día $x$, el parámetro $\beta_1$ corresponde a la pendiente de la recta que indica cuántas unidades promedio aumenta o disminuye la demanda por cada día transcurrido, y $\beta_0$ representa el intercepto u ordenada al origen cuando $x$ toma el valor cero.

Para calcular los valores óptimos de $\beta_1$ y $\beta_0$ sobre $n$ días observados, la librería Scikit-learn aplica el método de mínimos cuadrados ordinarios, el cual minimiza la suma de las diferencias al cuadrado entre los valores reales $y_i$ y los valores predichos $\hat{y}_i$. Las expresiones analíticas de ambos coeficientes son:

$$\beta_1 = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^{n} (x_i - \bar{x})^2}$$

$$\beta_0 = \bar{y} - \beta_1 \bar{x}$$

Donde $\bar{x}$ es la media aritmética de los índices temporales diarios del periodo analizado y $\bar{y}$ es el promedio diario de unidades vendidas durante el mismo intervalo. Para construir la serie diaria sin huecos en días sin movimiento, la librería Pandas genera un calendario continuo desde el primer hasta el último día de la ventana histórica y asigna cero unidades a las fechas sin registros de salida.

## 2.4. Métricas Estadísticas de Validación.-

Todo modelo predictivo requiere métricas objetivas que indiquen qué tan cercana es la recta ajustada respecto al comportamiento real de las ventas. El sistema calcula tres indicadores estándar luego de entrenar cada modelo con los datos históricos.

El Error Cuadrático Medio, simbolizado como $MSE$, calcula el promedio de los errores elevados al cuadrado y penaliza con mayor peso las desviaciones grandes respecto a la tendencia:

$$MSE = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2$$

La Raíz del Error Cuadrático Medio, simbolizada como $RMSE$, aplica la raíz cuadrada sobre el $MSE$ para devolver la magnitud del error promedio en unidades de producto por día, facilitando su interpretación operativa directa:

$$RMSE = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2}$$

El Coeficiente de Determinación, simbolizado como $R^2$, expresa la proporción de la variabilidad total de las ventas diarias que logra explicar la variable temporal mediante la recta de regresión:

$$R^2 = 1 - \frac{\sum_{i=1}^{n} (y_i - \hat{y}_i)^2}{\sum_{i=1}^{n} (y_i - \bar{y})^2}$$

Un valor de $R^2$ cercano a uno indica que la demanda sigue una tendencia lineal definida, mientras que un valor menor refleja que existen fluctuaciones aleatorias o estacionales por encima de la tendencia general, siendo necesario revisar el $RMSE$ para conocer la dispersión diaria en unidades físicas.

## 2.5. Control Estadístico de Inventarios y Reglas de Alerta.-

Conocer la demanda proyectada no basta por sí solo para decidir cuándo comprar mercadería, ya que los proveedores tardan varios días en entregar un pedido y las ventas reales pueden variar alrededor del promedio estimado. Para controlar este riesgo operativo se calculan dos umbrales fundamentales de ingeniería de inventarios.

El Stock de Seguridad, simbolizado como $SS$, constituye una reserva mínima destinada a absorber incrementos imprevistos de la demanda durante el tiempo de entrega del proveedor:

$$SS = Z \cdot \sigma_d \cdot \sqrt{L}$$

En esta ecuación, $Z$ representa el factor estadístico asociado al nivel de servicio deseado bajo una distribución normal; en el sistema se adopta $Z = 1.65$, valor que corresponde a un nivel de servicio del $95\%$. La variable $\sigma_d$ corresponde a la desviación estándar muestral de la demanda diaria histórica y $L$ indica el tiempo de entrega del proveedor medido en días.

El Punto de Reorden, simbolizado como $ROP$, establece la cantidad mínima de existencias que dispara la necesidad de emitir una nueva orden de compra para evitar quiebres de stock mientras llega el pedido:

$$ROP = (\hat{d} \cdot L) + SS$$

Donde $\hat{d}$ es el promedio de la demanda diaria proyectada por la recta de regresión para el horizonte futuro de cuatro semanas. A partir de la comparación entre el stock actual en almacén y los valores calculados de $SS$ y $ROP$, el sistema asigna automáticamente uno de tres estados operativos:

- **Óptimo:** el stock actual es estrictamente mayor al punto de reorden $ROP$.
- **En Punto de Reorden:** el stock actual es menor o igual al punto de reorden $ROP$, pero todavía se mantiene por encima del stock de seguridad $SS$.
- **Crítico:** el stock actual es menor o igual al stock de seguridad $SS$ o ha llegado a cero unidades.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# III. Marco Práctico.-

## 3.1. Implementación del Sistema Web y Carga de Datos Históricos.-

El sistema se implementó en Python 3.14 utilizando Django 6.1.4 como framework web, SQLite como motor de base de datos relacional, Scikit-learn 1.10.0 para el entrenamiento de regresión lineal, Pandas 3.1.2 y NumPy 2.5.5 para el armado de series temporales y Matplotlib 3.11.2 para la generación de gráficos estadísticos de alta resolución. La aplicación se estructuró bajo el proyecto `config` y la aplicación modular `inventario`.

En el módulo `inventario/services.py` se programaron las funciones transaccionales `registrar_venta_rapida` y `registrar_entrada_inventario` con el decorador `@transaction.atomic` y bloqueo de fila mediante `select_for_update`. De este modo, al confirmar una venta rápida, el sistema verifica que el saldo físico cubra la cantidad solicitada, descuenta el stock, crea los registros en `Venta` y `DetalleVenta`, inserta la salida en `MovimientoInventario` y ejecuta `recalcular_y_guardar_prediccion` en `inventario/predictor.py` para actualizar las métricas del producto al instante. Además, todas las rutas del sistema quedaron protegidas mediante autenticación con las plantillas nativas de inicio de sesión y cambio de contraseña incluidas en Django.

Para contar con datos experimentales reproducibles dentro del rubro de una comercializadora de equipos e insumos para terminales punto de venta, se ejecutó el script `seed_data.py`. Este script registró cinco productos representativos y generó un historial continuo de doce semanas, equivalente a $n = 84$ días de facturación diaria, incorporando pendiente de tendencia positiva y variación aleatoria controlada con un leve incremento comercial durante los fines de semana.

## 3.2. Resultados Numéricos y Desarrollo Paso a Paso.-

Al ejecutar el script `generar_reporte_numerico.py` sobre la base de datos poblada, se entrenaron los cinco modelos de regresión lineal para una ventana histórica de $84$ días y se proyectó la demanda futura para las próximas cuatro semanas, equivalentes a $28$ días desde $x = 85$ hasta $x = 112$. Los resultados consolidados de los cinco artículos se presentan en la Tabla Nro. 1.

**Tabla Nro. 1. Parámetros Predictivos e Indicadores de Reposición Obtenidos por Producto**

| SKU | Producto | Stock | $\beta_0$ | $\beta_1$ | $R^2$ | $RMSE$ | $\hat{d}$ | $\sigma_d$ | $SS$ | $ROP$ | Estado |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `CAJ-004` | Gaveta Metálica Portamonedas | 67 | 2.6328 | 0.0274 | 0.3882 | 0.8343 | 5.33 | 1.0730 | 4.68 | 42.01 | Óptimo |
| `IMP-002` | Impresora Térmica 80mm | 44 | 4.8233 | 0.0904 | 0.7611 | 1.2286 | 13.73 | 2.5286 | 9.33 | 77.98 | En Punto de Reorden |
| `LEC-003` | Lector Código de Barras 2D | 3 | 4.7866 | 0.0412 | 0.4083 | 1.2014 | 8.84 | 1.5712 | 5.18 | 40.55 | Crítico |
| `PAP-005` | Caja Rollos Papel Térmico | 38 | 8.9185 | 0.1064 | 0.7610 | 1.4460 | 19.40 | 2.9752 | 8.50 | 66.70 | En Punto de Reorden |
| `TPV-001` | Terminal Punto de Venta 15" | 86 | 3.4636 | 0.0544 | 0.7060 | 0.8506 | 8.82 | 1.5781 | 6.38 | 59.29 | Óptimo |

**Interpretación literal:** La Tabla Nro. 1 demuestra que todos los artículos presentan una pendiente $\beta_1$ positiva en su historial trimestral de ventas; al comparar el stock físico disponible frente a los umbrales calculados, dos productos permanecen en estado Óptimo, dos han ingresado al estado En Punto de Reorden y un artículo se encuentra en estado Crítico.

A continuación se detalla el procedimiento matemático paso a paso realizado por el sistema para tres productos representativos que cubren los tres niveles de alerta.

### 3.2.1. Desarrollo Numérico para `IMP-002`: Impresora Térmica de Tickets 80mm USB/LAN.-

Este artículo registra un stock actual de $44$ unidades, un tiempo de entrega de $L = 5$ días, un factor de nivel de servicio $Z = 1.65$ y un total acumulado de $728$ unidades vendidas durante los $n = 84$ días históricos.

1. Cálculo de las medias aritméticas de las series:

$$\bar{x} = \frac{1 + 2 + \dots + 84}{84} = 42.5000$$

$$\bar{y} = \frac{728}{84} = 8.6667 \text{ unidades por día}$$

2. Cálculo de la pendiente $\beta_1$ y del intercepto $\beta_0$ usando las sumatorias de desviaciones obtenidas sobre la serie diaria:

$$\sum_{i=1}^{84} (x_i - \bar{x})(y_i - \bar{y}) = 4466.0000, \quad \sum_{i=1}^{84} (x_i - \bar{x})^2 = 49385.0000$$

$$\beta_1 = \frac{4466.0000}{49385.0000} = 0.090432$$

$$\beta_0 = 8.6667 - (0.090432 \cdot 42.5000) = 4.8233$$

$$\hat{y} = 4.8233 + 0.090432 x$$

3. Proyección de demanda para las próximas cuatro semanas, desde $x = 85$ hasta $x = 112$:

$$\hat{y}_{85} = 4.8233 + (0.090432 \cdot 85) = 12.5100 \text{ unidades}$$

$$\hat{y}_{112} = 4.8233 + (0.090432 \cdot 112) = 14.9517 \text{ unidades}$$

Al promediar los veintiocho días proyectados se obtiene $\hat{d} = 13.7309$ unidades por día, lo que equivale a una demanda total proyectada de $384.46$ unidades para el próximo mes operativo.

4. Cálculo de las métricas estadísticas de ajuste:

$$\sum_{i=1}^{84} (y_i - \hat{y}_i)^2 = 126.7949, \quad \sum_{i=1}^{84} (y_i - \bar{y})^2 = 530.6667$$

$$MSE = \frac{126.7949}{84} = 1.5095$$

$$RMSE = \sqrt{1.5095} = 1.2286 \text{ unidades por día}$$

$$R^2 = 1 - \frac{126.7949}{530.6667} = 0.7611$$

5. Cálculo del Stock de Seguridad $SS$ y del Punto de Reorden $ROP$ con desviación estándar muestral diaria $\sigma_d = 2.5286$ unidades por día:

$$SS = 1.65 \cdot 2.5286 \cdot \sqrt{5} = 9.33 \text{ unidades}$$

$$ROP = (13.7309 \cdot 5) + 9.33 = 77.98 \text{ unidades}$$

**Interpretación literal:** El modelo lineal explica el $76.11\%$ de la variabilidad de las ventas de `IMP-002` con un error promedio $RMSE$ de $1.23$ unidades diarias. Aunque existen $44$ impresoras en almacén, dicha cantidad es menor al punto de reorden de $77.98$ unidades y mayor al stock de seguridad de $9.33$ unidades, por lo cual el sistema clasifica al producto En Punto de Reorden para generar la reposición antes de afectar la reserva mínima.

### 3.2.2. Desarrollo Numérico para `TPV-001`: Terminal Punto de Venta Touch POS-15".-

Este producto presenta un stock actual de $86$ unidades, un tiempo de entrega $L = 6$ días, $Z = 1.65$ y un total histórico de $485$ unidades vendidas en $n = 84$ días.

1. Cálculo de las medias aritméticas:

$$\bar{x} = 42.5000, \quad \bar{y} = \frac{485}{84} = 5.7738 \text{ unidades por día}$$

2. Cálculo de los coeficientes de regresión lineal:

$$\sum_{i=1}^{84} (x_i - \bar{x})(y_i - \bar{y}) = 2684.5000, \quad \sum_{i=1}^{84} (x_i - \bar{x})^2 = 49385.0000$$

$$\beta_1 = \frac{2684.5000}{49385.0000} = 0.054359$$

$$\beta_0 = 5.7738 - (0.054359 \cdot 42.5000) = 3.4636$$

$$\hat{y} = 3.4636 + 0.054359 x$$

3. Proyección de demanda para las siguientes cuatro semanas:

$$\hat{y}_{85} = 3.4636 + (0.054359 \cdot 85) = 8.0841 \text{ unidades}$$

$$\hat{y}_{112} = 3.4636 + (0.054359 \cdot 112) = 9.5517 \text{ unidades}$$

La demanda diaria promedio proyectada alcanza $\hat{d} = 8.8179$ unidades por día, sumando $246.90$ terminales proyectadas en veintiocho días.

4. Cálculo de métricas estadísticas:

$$\sum_{i=1}^{84} (y_i - \hat{y}_i)^2 = 60.7769, \quad \sum_{i=1}^{84} (y_i - \bar{y})^2 = 206.7024$$

$$MSE = \frac{60.7769}{84} = 0.7235, \quad RMSE = \sqrt{0.7235} = 0.8506 \text{ unidades por día}$$

$$R^2 = 1 - \frac{60.7769}{206.7024} = 0.7060$$

5. Cálculo de $SS$ y $ROP$ con $\sigma_d = 1.5781$ unidades por día:

$$SS = 1.65 \cdot 1.5781 \cdot \sqrt{6} = 6.38 \text{ unidades}$$

$$ROP = (8.8179 \cdot 6) + 6.38 = 59.29 \text{ unidades}$$

**Interpretación literal:** Para `TPV-001`, el ajuste lineal obtiene un $R^2$ de $0.7060$ y un $RMSE$ inferior a una unidad diaria, con una tendencia creciente de $0.0544$ unidades por día. Al comparar el inventario disponible de $86$ unidades frente al punto de reorden de $59.29$ unidades, se verifica que existe cobertura holgada durante los seis días de entrega del proveedor, manteniéndose en estado Óptimo.

### 3.2.3. Desarrollo Numérico para `LEC-003`: Lector de Código de Barras Láser 2D Inalámbrico.-

Este artículo registra un stock actual de $3$ unidades, un tiempo de entrega $L = 4$ días, $Z = 1.65$ y $549$ unidades vendidas en $n = 84$ días.

1. Medias aritméticas y coeficientes de regresión:

$$\bar{x} = 42.5000, \quad \bar{y} = \frac{549}{84} = 6.5357 \text{ unidades por día}$$

$$\beta_1 = \frac{2032.5000}{49385.0000} = 0.041156, \quad \beta_0 = 6.5357 - (0.041156 \cdot 42.5000) = 4.7866$$

$$\hat{y} = 4.7866 + 0.041156 x$$

2. Proyección futura y métricas de error:

$$\hat{y}_{85} = 8.2849 \text{ uds}, \quad \hat{y}_{112} = 9.3961 \text{ uds}, \quad \hat{d} = 8.8405 \text{ unidades por día}$$

$$MSE = \frac{121.2434}{84} = 1.4434, \quad RMSE = 1.2014 \text{ uds/día}, \quad R^2 = 1 - \frac{121.2434}{204.8929} = 0.4083$$

3. Indicadores de seguridad y reorden con $\sigma_d = 1.5712$ unidades por día:

$$SS = 1.65 \cdot 1.5712 \cdot \sqrt{4} = 5.18 \text{ unidades}$$

$$ROP = (8.8405 \cdot 4) + 5.18 = 40.55 \text{ unidades}$$

**Interpretación literal:** En el caso de `LEC-003`, la pendiente moderada frente a la dispersión diaria produce un $R^2$ de $0.4083$, aunque el error absoluto se mantiene acotado en $1.20$ unidades por día. Al contar únicamente con $3$ unidades físicas frente a un stock de seguridad de $5.18$ unidades y un punto de reorden de $40.55$ unidades, el sistema activa la alerta de estado Crítico para advertir riesgo inmediato de quiebre de stock.

## 3.3. Análisis Gráfico de Resultados.-

Con el fin de respaldar visualmente el comportamiento de los modelos entrenados y el estado global del almacén, el script `generar_reporte_numerico.py` generó los gráficos estadísticos exportados en formato de alta resolución.

![Gráfico Nro. 1. Comparación de Ventas Reales vs. Predicción de Demanda](/home/juan/Documentos/ubi/5semestre/taller de sistemas/Proyecto/reportes/Grafico_1_Regresion.png){width=98%}

**Gráfico Nro. 1. Comparación de Ventas Reales vs. Predicción de Demanda.**

**Interpretación literal:** El Gráfico Nro. 1 muestra los puntos reales de venta diaria entre el día uno y el día ochenta y cuatro junto con la recta continua de regresión lineal y su prolongación punteada hacia el horizonte futuro de veintiocho días. Se observa que tanto `IMP-002` como `TPV-001` mantienen una trayectoria ascendente sostenida y los valores diarios observados se distribuyen de forma simétrica alrededor de la recta ajustada.

![Gráfico Nro. 2. Comparación de Stock Actual frente al Punto de Reorden y Stock de Seguridad](/home/juan/Documentos/ubi/5semestre/taller de sistemas/Proyecto/reportes/Grafico_2_Inventario_ROP.png){width=94%}

**Gráfico Nro. 2. Comparación de Stock Actual frente al Punto de Reorden y Stock de Seguridad.**

**Interpretación literal:** El Gráfico Nro. 2 contrasta las existencias actuales en azul frente al punto de reorden en amarillo y al stock de seguridad en rojo para los cinco artículos. Se comprueba visualmente que `CAJ-004` y `TPV-001` superan con margen sus barras de $ROP$, mientras que `IMP-002` y `PAP-005` quedan por debajo del $ROP$ y `LEC-003` cae incluso por debajo de su barra de stock de seguridad.

## 3.4. Validación Experimental y Evidencia del Sistema en Funcionamiento.-

La verificación técnica de la aplicación se realizó mediante pruebas unitarias e integración en Django y mediante pruebas interactivas en navegador sobre el servidor local en ejecución. Al ejecutar `python manage.py test -v 2`, las siete pruebas implementadas en `inventario/tests.py` finalizaron correctamente en $7.629$ segundos, validando el cálculo exacto de $\beta_0$, $\beta_1$, $MSE$, $RMSE$, $R^2$, $SS$ y $ROP$ contra una serie lineal determinística, la clasificación de los tres estados de alerta, el rechazo de ventas cuando la cantidad solicitada supera el saldo en almacén, el descuento atómico de inventario con recálculo automático, la protección de rutas mediante autenticación y las operaciones completas de creación, edición, listado, kardex y exportación CSV.

A continuación se presentan las capturas reales obtenidas de la aplicación funcionando en el servidor web local.

![Figura Nro. 1. Pantalla de Inicio de Sesión con Plantilla Nativa de Django](/home/juan/Documentos/ubi/5semestre/taller de sistemas/Proyecto/reportes/captura_1_login.png){width=85%}

**Figura Nro. 1. Pantalla de Inicio de Sesión con Plantilla Nativa de Django.**

**Interpretación literal:** La Figura Nro. 1 muestra el formulario de autenticación generado mediante la vista `LoginView` y la plantilla integrada `admin/login.html` de Django, el cual protege el acceso al tablero y a todos los módulos operativos de ventas, productos y almacén.

![Figura Nro. 2. Tablero Principal de Gestión Comercial, Alertas e Ingreso Rápido](/home/juan/Documentos/ubi/5semestre/taller de sistemas/Proyecto/reportes/captura_2_tablero.png){width=96%}

**Figura Nro. 2. Tablero Principal de Gestión Comercial, Alertas e Ingreso Rápido.**

**Interpretación literal:** La Figura Nro. 2 evidencia el funcionamiento del tablero principal con las cuatro tarjetas resumen superiores, la tabla de existencias con las etiquetas de estado `Óptimo`, `En Punto de Reorden` y `Crítico`, la barra de búsqueda y filtros por estado y los formularios laterales para confirmar ventas rápidas o validar recepciones de mercadería con recálculo inmediato.

![Figura Nro. 3. Gráfica Interactiva de Regresión Lineal y Panel de Parámetros Matemáticos para IMP-002](/home/juan/Documentos/ubi/5semestre/taller de sistemas/Proyecto/reportes/captura_3_modelo_graficos.png){width=96%}

**Figura Nro. 3. Gráfica Interactiva de Regresión Lineal y Panel de Parámetros Matemáticos para IMP-002.**

**Interpretación literal:** La Figura Nro. 3 presenta el módulo interactivo de análisis predictivo donde al seleccionar `IMP-002` se despliega en Chart.js la serie histórica de ochenta y cuatro días junto con la recta $\hat{y} = 4.8233 + 0.0904 x$, la proyección de veintiocho días y las tarjetas numéricas con $R^2 = 0.7611$, $RMSE = 1.23$, $SS = 9.33$ unidades y $ROP = 77.98$ unidades.

![Figura Nro. 4. Vista Consolidada de Modelos Predictivos y Exportación CSV](/home/juan/Documentos/ubi/5semestre/taller de sistemas/Proyecto/reportes/captura_4_predicciones.png){width=96%}

**Figura Nro. 4. Vista Consolidada de Modelos Predictivos y Exportación CSV.**

**Interpretación literal:** La Figura Nro. 4 muestra la vista dedicada al resumen comparativo de ecuaciones de regresión y métricas estadísticas de todo el catálogo activo, junto con el botón superior para recalcular los modelos en lote y descargar el reporte consolidado en formato CSV.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# IV. Conclusiones.-

El desarrollo e implementación del sistema web comercial con capacidades predictivas permitió alcanzar el objetivo general planteado, comprobando que la combinación de una aplicación web transaccional en Python con un motor estadístico de aprendizaje automático supervisado permite reemplazar las estimaciones empíricas por umbrales cuantitativos medibles para la reposición de inventarios.

En cuanto al primer objetivo específico, se diseñó e implementó satisfactoriamente la arquitectura relacional en Django mediante cinco entidades vinculadas con integridad referencial. Las transacciones de venta e ingreso de mercadería ejecutadas bajo bloques atómicos aseguraron la consistencia entre el saldo físico de cada producto y su bitácora de movimientos en el kardex, evitando descuentos cuando el stock resulta insuficiente y manteniendo el registro histórico diario requerido por el modelo matemático.

Respecto al segundo objetivo específico, el servicio predictivo construido con Scikit-learn, Pandas y NumPy procesó series diarias continuas de ochenta y cuatro días para los cinco productos tecnológicos del catálogo y proyectó el consumo de las siguientes cuatro semanas. En los artículos con tendencia comercial marcada se obtuvieron ajustes sólidos, alcanzando un coeficiente $R^2$ de $0.7611$ y un $RMSE$ de $1.2286$ unidades por día en `IMP-002`, $R^2 = 0.7610$ con $RMSE = 1.4460$ en `PAP-005` y $R^2 = 0.7060$ con $RMSE = 0.8506$ en `TPV-001`. En los productos con pendiente más moderada frente a la dispersión diaria, como `CAJ-004` y `LEC-003`, los valores de $R^2$ fueron de $0.3882$ y $0.4083$, manteniendo errores $RMSE$ acotados de $0.8343$ y $1.2014$ unidades diarias, lo que demuestra la utilidad de la regresión simple en tendencias lineales y deja abierta la incorporación futura de variables estacionales para series con mayor ruido.

Sobre el tercer objetivo específico, la automatización del cálculo del stock de seguridad al $95\%$ de nivel de servicio y del punto de reorden permitió generar alertas tempranas directamente ligadas a la proyección $\hat{d}$ de cada producto. De este modo, el sistema distinguió con precisión los artículos `TPV-001` y `CAJ-004` en estado Óptimo, identificó `IMP-002` con stock de $44$ frente a un $ROP$ de $77.98$ y `PAP-005` con stock de $38$ frente a un $ROP$ de $66.70$ en estado En Punto de Reorden, y alertó sobre `LEC-003` en estado Crítico al contar con $3$ unidades por debajo de su stock de seguridad de $5.18$ unidades.

Finalmente, en cumplimiento del cuarto objetivo específico, la validación experimental mediante el script de cálculo paso a paso, las capturas de la aplicación en funcionamiento y la aprobación de las siete pruebas automatizadas en Django confirmaron tanto la exactitud matemática de las ecuaciones implementadas como la estabilidad operativa de todos los módulos web del sistema.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# V. Bibliografía.-

- PYTHON FOR DATA ANALYSIS, WES MCKINNEY, 3.ª EDICIÓN, PÁGINAS 120-265.
- HANDS-ON MACHINE LEARNING WITH SCIKIT-LEARN, KERAS, AND TENSORFLOW, AURÉLIEN GÉRON, 3.ª EDICIÓN, PÁGINAS 115-158.
- ADMINISTRACIÓN DE OPERACIONES: PRODUCCIÓN Y CADENA DE SUMINISTROS, RICHARD B. CHASE Y F. ROBERT JACOBS, 15.ª EDICIÓN, PÁGINAS 524-560.
- DJANGO FOR PROFESSIONALS, WILLIAM S. VINCENT, 4.ª EDICIÓN, PÁGINAS 1-140.
- https://docs.djangoproject.com/en/6.0/
- https://scikit-learn.org/stable/modules/linear_model.html
- https://pandas.pydata.org/docs/
- https://numpy.org/doc/stable/
- https://matplotlib.org/stable/contents.html
