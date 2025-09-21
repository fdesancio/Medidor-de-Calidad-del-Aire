La versión 1 del código tiene funcionalidad para conectarse a una red WiFi (solo fue probado con redes WiFi libres, aún no se probó en una red con contraseña) y enviar status updates por serial (Baud 115200). Una vez conectado a la red, la ESP envía un mensaje de confirmación por serial, imprime la IP local a la que se conectó (customizable mediante el código) y comienza a imprimir los valores de medición por el mismo canal. A su vez, broadcastea los valores a través de UDP. Para esto existe una sección de configuración en el código .ino, la cual permite seleccionar IP local del RECEPTOR y el puerto en el que dicho receptor estará esperando el paquete de datos. Solo fue probado el funcionamiento y comunicación dentro de una misma subred.

TODO:
	Probar conexión con redes con contraseña
	Probar comunicación sensor-receptor entre diferentes subredes
	
El código de python utiliza pandas y openpyxl para extraer los paquetes recibidos por UDP y convertirlos a una tabla en formato excel. El funcionamiento es simple: al ejecutarse el código, el mismo devuelve los valores por consola a medida que son recibidos. Al llegar a la cantidad de valores especificada en la variable MAX_ROWS_BEFORE_SAVE, se graban todos los valores obtenidos en una tabla de excel, en el mismo directorio donde está almacenado el código. 

NOTA: 
	MACs: 
	90:70:31:5C:33:14
	8C:8F:31:5C:33:14

