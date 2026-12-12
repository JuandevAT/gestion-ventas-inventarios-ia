**Sistema Web de Gestión de Ventas e Inventarios con Predicción de Demanda**  
Proyecto final de la materia **Taller de Sistemas I** (Universidad Boliviana de Informática).  
**Requisitos e Instalación**  
```  
python3 -m venv .venv  
 source .venv/bin/activate  
 pip install -r requirements.txt  
   
```  
**Inicialización y Carga de Datos**  
```  
python manage.py migrate  
 python seed_data.py  
 python manage.py createsuperuser  
   
```  
**Ejecución del Servidor Web**  
```  
python manage.py runserver  
   
```  
Acceder en el navegador a `http://127.0.0.1:8000/`.  
O con el comando directo desde el directorio  
 .venv/bin/python manage.py runserver  
**Generación de Reporte Numérico y Gráficos**  
```  
python generar_reporte_numerico.py  
   
```  
Los resultados exactos y los gráficos en alta resolución (`300 DPI`) se guardan en la carpeta `reportes/`.  
**Pruebas Automatizadas**  
```  
python manage.py test -v 2  
   
```  
