"""Genera el reporte numérico paso a paso y los gráficos en alta resolución para el informe."""

import os
from pathlib import Path

import django
import matplotlib
import numpy as np

matplotlib.use('Agg')
import matplotlib.pyplot as plt


def configurar_django():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    django.setup()


def generar_texto_paso_a_paso(res) -> str:
    prod = res.producto
    n = res.dias_analizados
    y_arr = np.array(res.demanda_historica, dtype=float)
    y_hat_arr = np.array(res.y_hat_historico, dtype=float)
    y_bar = res.y_bar
    sse = float(np.sum((y_arr - y_hat_arr) ** 2))
    sst = float(np.sum((y_arr - y_bar) ** 2))
    x_primero_fut = res.x_futuro[0]
    y_primero_fut = res.y_hat_futuro[0]
    x_ultimo_fut = res.x_futuro[-1]
    y_ultimo_fut = res.y_hat_futuro[-1]

    lineas = [
        '=' * 78,
        f'PRODUCTO DE MUESTRA: {prod.sku} - {prod.nombre}',
        f'Categoría: {prod.categoria} | Stock Actual: {prod.stock_actual} uds | '
        f'Lead Time (L): {prod.lead_time_dias} días | Z: {prod.nivel_servicio_z}',
        '-' * 78,
        '1. Medias de las variables (n = 84 días):',
        f'   x̄ = (1 + 2 + ... + {n}) / {n} = {res.x_bar:.4f}',
        f'   ȳ = (Σ y_i) / {n} = {np.sum(y_arr):.0f} / {n} = {y_bar:.4f} uds/día',
        '',
        '2. Cálculo de la pendiente (β₁) y del intercepto (β₀):',
        f'   Σ (x_i - x̄)(y_i - ȳ) = {res.sum_xy_dev:.4f}',
        f'   Σ (x_i - x̄)²         = {res.sum_xx_dev:.4f}',
        f'   β₁ = {res.sum_xy_dev:.4f} / {res.sum_xx_dev:.4f} = {res.beta_1:.6f}',
        f'   β₀ = {y_bar:.4f} - ({res.beta_1:.6f} * {res.x_bar:.4f}) = {res.beta_0:.4f}',
        f'   Ecuación resultante: ŷ = {res.beta_0:.4f} + {res.beta_1:.6f} * x',
        '',
        '3. Proyección de demanda para las próximas 4 semanas (x = 85..112):',
        f'   Día x={x_primero_fut}: ŷ_{x_primero_fut} = {res.beta_0:.4f} + ({res.beta_1:.6f} * {x_primero_fut}) = {y_primero_fut:.4f} uds',
        f'   Día x={x_ultimo_fut}: ŷ_{x_ultimo_fut} = {res.beta_0:.4f} + ({res.beta_1:.6f} * {x_ultimo_fut}) = {y_ultimo_fut:.4f} uds',
        f'   Demanda diaria promedio proyectada (d̂) = {res.d_hat:.4f} uds/día',
        f'   Demanda total proyectada (28 días)     = {res.demanda_total_proyectada:.2f} uds',
        '',
        '4. Métricas de validación estadística:',
        f'   Σ (y_i - ŷ_i)² = {sse:.4f}',
        f'   Σ (y_i - ȳ)²   = {sst:.4f}',
        f'   MSE  = {sse:.4f} / {n} = {res.mse:.4f}',
        f'   RMSE = √({res.mse:.4f}) = {res.rmse:.4f} uds/día',
        f'   R²   = 1 - ({sse:.4f} / {sst:.4f}) = {res.r2:.4f} ({res.r2 * 100:.2f}%)',
        '',
        '5. Cálculo de Stock de Seguridad (SS) y Punto de Reorden (ROP):',
        f'   Desviación estándar muestral diaria (σ_d) = {res.sigma_d:.4f} uds/día',
        f'   SS  = Z * σ_d * √L = {prod.nivel_servicio_z:.2f} * {res.sigma_d:.4f} * √{prod.lead_time_dias} = {res.stock_seguridad:.2f} uds',
        f'   ROP = (d̂ * L) + SS = ({res.d_hat:.4f} * {prod.lead_time_dias}) + {res.stock_seguridad:.2f} = {res.punto_reorden:.2f} uds',
        f'   Evaluación: Stock actual ({prod.stock_actual}) frente a ROP ({res.punto_reorden:.2f}) y SS ({res.stock_seguridad:.2f}) -> {res.estado_alerta}',
    ]
    return '\n'.join(lineas)


def generar_grafico_regresion(resultados_muestra, salida_path: Path):
    plt.style.use('seaborn-v0_8-whitegrid')
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.2), dpi=300)

    for ax, res in zip(axes, resultados_muestra):
        x_hist = np.array(res.x_historico)
        y_hist = np.array(res.demanda_historica)
        y_hat_hist = np.array(res.y_hat_historico)
        x_fut = np.array(res.x_futuro)
        y_hat_fut = np.array(res.y_hat_futuro)

        ax.scatter(
            x_hist,
            y_hist,
            color='#475569',
            alpha=0.7,
            s=20,
            label='Ventas reales (días 1–84)',
        )
        ax.plot(
            x_hist,
            y_hat_hist,
            color='#4338ca',
            linewidth=2.2,
            label=f'Regresión lineal (R²={res.r2:.3f})',
        )
        ax.plot(
            np.concatenate(([x_hist[-1]], x_fut)),
            np.concatenate(([y_hat_hist[-1]], y_hat_fut)),
            color='#059669',
            linestyle='--',
            linewidth=2.2,
            label='Proyección IA (días 85–112)',
        )
        ax.axvline(x=84.5, color='#94a3b8', linestyle=':', linewidth=1.2)

        ax.set_title(
            f'{res.producto.sku}: {res.producto.nombre}\n'
            f'ŷ = {res.beta_0:.2f} + {res.beta_1:.4f}x | RMSE = {res.rmse:.2f} uds',
            fontsize=9.5,
            fontweight='bold',
            pad=8,
        )
        ax.set_xlabel('Índice temporal diario (x)', fontsize=9)
        ax.set_ylabel('Unidades vendidas (y)', fontsize=9)
        ax.legend(loc='upper left', fontsize=8, frameon=True)
        ax.tick_params(labelsize=8)

    fig.suptitle(
        'Gráfico Nro. 1. Comparación de Ventas Reales vs. Predicción de Demanda',
        fontsize=11.5,
        fontweight='bold',
        y=0.99,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(salida_path, dpi=300)
    plt.close(fig)


def generar_grafico_inventario_rop(todos_resultados, salida_path: Path):
    plt.style.use('seaborn-v0_8-whitegrid')
    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=300)

    skus = [r.producto.sku for r in todos_resultados]
    stock = [r.producto.stock_actual for r in todos_resultados]
    rop = [r.punto_reorden for r in todos_resultados]
    ss = [r.stock_seguridad for r in todos_resultados]

    x = np.arange(len(skus))
    ancho = 0.25

    barras_stock = ax.bar(x - ancho, stock, ancho, label='Stock Actual', color='#2563eb')
    barras_rop = ax.bar(x, rop, ancho, label='Punto de Reorden (ROP)', color='#f59e0b')
    barras_ss = ax.bar(x + ancho, ss, ancho, label='Stock de Seguridad (SS)', color='#dc2626')

    for barras in (barras_stock, barras_rop, barras_ss):
        for barra in barras:
            altura = barra.get_height()
            ax.annotate(
                f'{altura:.1f}',
                xy=(barra.get_x() + barra.get_width() / 2, altura),
                xytext=(0, 3),
                textcoords='offset points',
                ha='center',
                va='bottom',
                fontsize=8,
            )

    etiquetas = [f'{r.producto.sku}\n({r.estado_alerta})' for r in todos_resultados]
    ax.set_xticks(x)
    ax.set_xticklabels(etiquetas, fontsize=8.5)
    ax.set_ylabel('Unidades en Inventario', fontsize=9.5)
    ax.set_title(
        'Gráfico Nro. 2. Comparación de Stock Actual frente al Punto de Reorden y Stock de Seguridad',
        fontsize=11,
        fontweight='bold',
        pad=12,
    )
    ax.legend(fontsize=9)
    ax.set_ylim(0, max(max(stock), max(rop)) * 1.18)

    plt.tight_layout()
    fig.savefig(salida_path, dpi=300)
    plt.close(fig)


def main():
    configurar_django()
    from inventario.models import Producto
    from inventario.predictor import calcular_prediccion_producto

    productos = list(Producto.objects.filter(activo=True).order_by('sku'))
    resultados = {prod.sku: calcular_prediccion_producto(prod) for prod in productos}

    muestra_skus = ['VND-MINI', 'VND-PRO']
    resultados_muestra = [resultados[sku] for sku in muestra_skus if sku in resultados]
    if not resultados_muestra:
        resultados_muestra = list(resultados.values())[:2]

    reportes_dir = Path(__file__).resolve().parent / 'reportes'
    reportes_dir.mkdir(exist_ok=True)

    bloques = [
        'REPORTE NUMÉRICO PASO A PASO - MODELO PREDICTIVO DE DEMANDA E INVENTARIOS',
        f'Total de productos analizados: {len(productos)}',
        '',
        'RESUMEN GENERAL DE RESULTADOS:',
    ]
    for res in resultados.values():
        bloques.append(
            f'- {res.producto.sku} ({res.producto.nombre}): '
            f'Stock={res.producto.stock_actual}, β₀={res.beta_0:.4f}, β₁={res.beta_1:.6f}, '
            f'R²={res.r2:.4f}, MSE={res.mse:.4f}, RMSE={res.rmse:.4f}, '
            f'd̂={res.d_hat:.4f}, σ_d={res.sigma_d:.4f}, '
            f'SS={res.stock_seguridad:.2f}, ROP={res.punto_reorden:.2f}, '
            f'Estado={res.estado_alerta}'
        )
    bloques.append('')

    for res in resultados_muestra:
        bloques.append(generar_texto_paso_a_paso(res))
        bloques.append('')

    texto_final = '\n'.join(bloques)
    print(texto_final)

    ruta_txt = reportes_dir / 'resultados_numericos.txt'
    ruta_txt.write_text(texto_final, encoding='utf-8')

    ruta_g1 = reportes_dir / 'Grafico_1_Regresion.png'
    ruta_g2 = reportes_dir / 'Grafico_2_Inventario_ROP.png'
    generar_grafico_regresion(resultados_muestra, ruta_g1)
    generar_grafico_inventario_rop(list(resultados.values()), ruta_g2)

    print(f'Archivo numérico guardado en: {ruta_txt}')
    print(f'Gráfico 1 guardado en: {ruta_g1}')
    print(f'Gráfico 2 guardado en: {ruta_g2}')


if __name__ == '__main__':
    main()
