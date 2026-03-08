import threading, multiprocessing, time

def cuenta():
    sum([i**2 for i in range(10**6)])  # Carga pesada

def mide_tiempo(metodo, nombre):
    inicio = time.time()
    procesos = [metodo(target=cuenta) for _ in range(4)]
    
    for p in procesos:
        p.start()
    for p in procesos:
        p.join()
        
    print(f"{nombre}: {time.time() - inicio:.2f} segundos")

if __name__ == "__main__":
    mide_tiempo(threading.Thread, "Threading")
    mide_tiempo(multiprocessing.Process, "Multiprocessing")