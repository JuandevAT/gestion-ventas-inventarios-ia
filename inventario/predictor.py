from dataclasses import dataclass
from datetime import date, timedelta
from typing import List, Optional

import numpy as np
import pandas as pd
from django.db.models import Sum
from django.db.models.functions import TruncDate
from django.utils import timezone
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

from .models import DetalleVenta, PrediccionDemanda, Producto


@dataclass
class ResultadoPrediccion:
    """Contiene las series temporales, parámetros de regresión e indicadores de inventario."""

    producto: Producto
    dias_analizados: int
    horizonte_dias: int
    fechas_historicas: List[date]
    x_historico: List[int]
    demanda_historica: List[float]
    y_hat_historico: List[float]
    fechas_futuras: List[date]
    x_futuro: List[int]
    y_hat_futuro: List[float]
    x_bar: float
    y_bar: float
    sum_xy_dev: float
    sum_xx_dev: float
    beta_0: float
    beta_1: float
    mse: float
    rmse: float
    r2: float
    sigma_d: float
    d_hat: float
    demanda_total_proyectada: float
    stock_seguridad: float
    punto_reorden: float
    estado_alerta: str


def clasificar_estado_inventario(
    stock_actual: int, stock_seguridad: float, punto_reorden: float
) -> str:
    """Clasifica el nivel de existencias frente al punto de reorden y stock de seguridad."""
    if stock_actual <= 0 or stock_actual <= stock_seguridad:
        return PrediccionDemanda.ESTADO_CRITICO
    if stock_actual <= punto_reorden:
        return PrediccionDemanda.ESTADO_REORDEN
    return PrediccionDemanda.ESTADO_OPTIMO


def obtener_serie_demanda_diaria(
    producto: Producto,
    dias_analizados: int = 84,
    fecha_fin: Optional[date] = None,
) -> pd.DataFrame:
    """Construye una serie diaria continua de ventas para los últimos `dias_analizados` días."""
    if fecha_fin is None:
        fecha_fin = timezone.localdate()
    fecha_inicio = fecha_fin - timedelta(days=dias_analizados - 1)

    ventas_diarias = (
        DetalleVenta.objects.filter(
            producto=producto,
            venta__fecha__date__gte=fecha_inicio,
            venta__fecha__date__lte=fecha_fin,
        )
        .annotate(dia=TruncDate('venta__fecha'))
        .values('dia')
        .annotate(total_unidades=Sum('cantidad'))
        .order_by('dia')
    )

    mapa_ventas = {
        registro['dia']: float(registro['total_unidades'] or 0)
        for registro in ventas_diarias
    }

    rango_fechas = pd.date_range(start=fecha_inicio, end=fecha_fin, freq='D')
    filas = []
    for idx, ts in enumerate(rango_fechas, start=1):
        dia_actual = ts.date()
        filas.append(
            {
                'x': idx,
                'fecha': dia_actual,
                'demanda': mapa_ventas.get(dia_actual, 0.0),
            }
        )
    return pd.DataFrame(filas)


def calcular_prediccion_producto(
    producto: Producto,
    dias_analizados: int = 84,
    horizonte_dias: int = 28,
    fecha_fin: Optional[date] = None,
) -> ResultadoPrediccion:
    """Entrena regresión lineal con scikit-learn y calcula métricas e indicadores SS y ROP."""
    df = obtener_serie_demanda_diaria(
        producto=producto,
        dias_analizados=dias_analizados,
        fecha_fin=fecha_fin,
    )

    x_vals = df['x'].to_numpy(dtype=float)
    y_vals = df['demanda'].to_numpy(dtype=float)
    x_matrix = x_vals.reshape(-1, 1)

    modelo = LinearRegression()
    modelo.fit(x_matrix, y_vals)

    beta_1 = float(modelo.coef_[0])
    beta_0 = float(modelo.intercept_)
    y_hat_hist = modelo.predict(x_matrix)

    mse = float(mean_squared_error(y_vals, y_hat_hist))
    rmse = float(np.sqrt(mse))
    r2 = float(r2_score(y_vals, y_hat_hist)) if np.var(y_vals) > 0 else 0.0

    x_bar = float(np.mean(x_vals))
    y_bar = float(np.mean(y_vals))
    sum_xy_dev = float(np.sum((x_vals - x_bar) * (y_vals - y_bar)))
    sum_xx_dev = float(np.sum((x_vals - x_bar) ** 2))

    ultimo_x = int(x_vals[-1])
    ultima_fecha = df['fecha'].iloc[-1]
    x_futuro = np.arange(ultimo_x + 1, ultimo_x + horizonte_dias + 1, dtype=float)
    y_hat_fut_raw = modelo.predict(x_futuro.reshape(-1, 1))
    y_hat_fut = np.clip(y_hat_fut_raw, 0.0, None)
    fechas_futuras = [
        ultima_fecha + timedelta(days=i) for i in range(1, horizonte_dias + 1)
    ]

    d_hat = float(np.mean(y_hat_fut))
    demanda_total_proyectada = float(np.sum(y_hat_fut))

    sigma_d = float(np.std(y_vals, ddof=1)) if len(y_vals) > 1 else 0.0
    lead_time = float(producto.lead_time_dias)
    z_factor = float(producto.nivel_servicio_z)

    stock_seguridad = float(z_factor * sigma_d * np.sqrt(lead_time))
    punto_reorden = float((d_hat * lead_time) + stock_seguridad)
    estado_alerta = clasificar_estado_inventario(
        stock_actual=producto.stock_actual,
        stock_seguridad=stock_seguridad,
        punto_reorden=punto_reorden,
    )

    return ResultadoPrediccion(
        producto=producto,
        dias_analizados=dias_analizados,
        horizonte_dias=horizonte_dias,
        fechas_historicas=df['fecha'].tolist(),
        x_historico=df['x'].astype(int).tolist(),
        demanda_historica=[round(float(v), 4) for v in y_vals],
        y_hat_historico=[round(float(v), 4) for v in y_hat_hist],
        fechas_futuras=fechas_futuras,
        x_futuro=x_futuro.astype(int).tolist(),
        y_hat_futuro=[round(float(v), 4) for v in y_hat_fut],
        x_bar=x_bar,
        y_bar=y_bar,
        sum_xy_dev=sum_xy_dev,
        sum_xx_dev=sum_xx_dev,
        beta_0=beta_0,
        beta_1=beta_1,
        mse=mse,
        rmse=rmse,
        r2=r2,
        sigma_d=sigma_d,
        d_hat=d_hat,
        demanda_total_proyectada=demanda_total_proyectada,
        stock_seguridad=stock_seguridad,
        punto_reorden=punto_reorden,
        estado_alerta=estado_alerta,
    )


def recalcular_y_guardar_prediccion(
    producto: Producto,
    dias_analizados: int = 84,
    horizonte_dias: int = 28,
) -> PrediccionDemanda:
    """Ejecuta el modelo predictivo para un producto y persiste los resultados."""
    resultado = calcular_prediccion_producto(
        producto=producto,
        dias_analizados=dias_analizados,
        horizonte_dias=horizonte_dias,
    )
    return PrediccionDemanda.objects.create(
        producto=producto,
        dias_analizados=dias_analizados,
        horizonte_dias=horizonte_dias,
        beta_0=resultado.beta_0,
        beta_1=resultado.beta_1,
        mse=resultado.mse,
        rmse=resultado.rmse,
        r2=resultado.r2,
        demanda_diaria_proyectada=resultado.d_hat,
        demanda_total_proyectada=resultado.demanda_total_proyectada,
        desviacion_std_diaria=resultado.sigma_d,
        stock_seguridad=resultado.stock_seguridad,
        punto_reorden=resultado.punto_reorden,
        estado_alerta=resultado.estado_alerta,
    )


def recalcular_todas_las_predicciones(
    dias_analizados: int = 84,
    horizonte_dias: int = 28,
) -> List[PrediccionDemanda]:
    """Recalcula y almacena las predicciones para todos los productos activos."""
    predicciones = []
    for producto in Producto.objects.filter(activo=True):
        predicciones.append(
            recalcular_y_guardar_prediccion(
                producto=producto,
                dias_analizados=dias_analizados,
                horizonte_dias=horizonte_dias,
            )
        )
    return predicciones
