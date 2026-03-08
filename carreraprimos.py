import multiprocessing
import math
import time


# Función para verificar si un número es primo
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


# Función que ejecutará cada proceso
def buscar_primos(inicio, fin, queue, stop_event):
    num = inicio
    while not stop_event.is_set():
        if es_primo(num):
            queue.put(num)
            print(num)
        num += 1
        if num >= fin:
            num = inicio


if __name__ == "__main__":
    inicio = 1
    fin = 10000000000000
    num_procesos = multiprocessing.cpu_count()
    duracion = 100  # segundos

    queue = multiprocessing.Queue()
    procesos = []
    stop_event = multiprocessing.Event()

    # medir tiempo de ejecución
    start_time = time.perf_counter()

    # dividir el rango entre los procesos
    rango = (fin - inicio) // num_procesos

    for i in range(num_procesos):
        sub_inicio = inicio + i * rango
        sub_fin = inicio + (i + 1) * rango if i < num_procesos - 1 else fin

        p = multiprocessing.Process(
            target=buscar_primos,
            args=(sub_inicio, sub_fin, queue, stop_event)
        )

        procesos.append(p)
        p.start()

    # Esperar 100 segundos
    time.sleep(duracion)
    
    # Señalar a los procesos que deben parar
    stop_event.set()
    
    for p in procesos:
        p.join()

    # obtener resultados de la cola
    primos = []
    while not queue.empty():
        primos.append(queue.get())

    primos.sort()

    end_time = time.perf_counter()
    elapsed = end_time - start_time

    print("\nNúmeros primos encontrados:")
    print(primos)
    print(f"Tiempo transcurrido: {elapsed:.4f} segundos")