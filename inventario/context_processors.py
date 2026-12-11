import math

from .models import PrediccionDemanda, Producto


def alertas_inventario(request):
    """Expone las alertas activas de reposición para la barra superior en todas las vistas."""
    if not getattr(request, 'user', None) or not request.user.is_authenticated:
        return {'systray_alertas': [], 'systray_alertas_count': 0}

    alertas = []
    for prod in Producto.objects.filter(activo=True).order_by('sku'):
        pred = prod.ultima_prediccion
        if pred and pred.estado_alerta in (
            PrediccionDemanda.ESTADO_CRITICO,
            PrediccionDemanda.ESTADO_REORDEN,
        ):
            alertas.append(
                {
                    'producto': prod,
                    'estado': pred.estado_alerta,
                    'rop': pred.punto_reorden,
                    'ss': pred.stock_seguridad,
                    'rop_entero': math.ceil(pred.punto_reorden),
                    'ss_entero': math.ceil(pred.stock_seguridad),
                }
            )

    return {
        'systray_alertas': alertas,
        'systray_alertas_count': len(alertas),
    }
