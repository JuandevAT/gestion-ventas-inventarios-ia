from django.urls import path

from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('productos/', views.productos_list, name='productos_list'),
    path('productos/nuevo/', views.producto_create, name='producto_create'),
    path('productos/<int:pk>/editar/', views.producto_edit, name='producto_edit'),
    path('productos/<int:pk>/eliminar/', views.producto_delete, name='producto_delete'),
    path('ventas/', views.ventas_list, name='ventas_list'),
    path('ventas/<int:pk>/', views.venta_detail, name='venta_detail'),
    path('movimientos/', views.movimientos_list, name='movimientos_list'),
    path('predicciones/', views.predicciones_list, name='predicciones_list'),
    path('predicciones/exportar-csv/', views.exportar_predicciones_csv, name='exportar_predicciones_csv'),
    path('venta-rapida/', views.registrar_venta_view, name='registrar_venta'),
    path('entrada-rapida/', views.registrar_entrada_view, name='registrar_entrada'),
    path('recalcular/', views.recalcular_todo_view, name='recalcular_todo'),
    path('api/producto/<int:pk>/prediccion/', views.api_prediccion_producto, name='api_prediccion_producto'),
]
