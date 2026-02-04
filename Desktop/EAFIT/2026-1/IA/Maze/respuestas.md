1. ¿Cómo cambia el comportamiento del algoritmo si cambiamos la función de costo?

Cuando todos los movimientos cuestan lo mismo, el algoritmo busca el camino más corto en cantidad de pasos, ayudándose de la distancia Manhattan para ir acercándose a la salida.

Si se cambia la función de costo y algunos movimientos cuestan más que otros, el algoritmo ya no solo busca el camino más corto, sino el que tenga menor costo total.
Esto hace que a veces el robot tome un camino más largo, pero que sea menos costoso, evitando zonas “difíciles” del laberinto.

2. ¿Qué sucede si hay múltiples salidas en el laberinto? ¿Cómo podrías modificar el algoritmo para manejar esto?

Si el laberinto tiene varias salidas, el algoritmo puede llegar a cualquiera de ellas y terminar cuando encuentre la primera.

Para manejar esto, se pueden guardar todas las salidas como posibles objetivos y modificar la condición para que el algoritmo termine cuando llegue a una de ellas.
También se puede cambiar la heurística para que calcule la distancia a la salida más cercana.

3. Modifica el laberinto por uno más grande y con otros tipos de obstáculos además de pared. ¿Qué limitación encuentras en el algoritmo?

Al usar un laberinto más grande y agregar otros obstáculos, el algoritmo empieza a tardar más y a usar más memoria, ya que tiene que revisar muchos más estados.

Otra limitación es que el algoritmo depende mucho de la heurística; si no es buena, puede explorar caminos que no sirven.
Además, si hay muchos tipos de obstáculos con distintos costos, el código se vuelve más complejo de manejar.