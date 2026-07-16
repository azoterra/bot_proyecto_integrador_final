import threading
import schedule
import time

def iniciar_hilo_planificador():

    def ejecutar():

        while True:
            schedule.run_pending()
            time.sleep(1)

    hilo = threading.Thread(target=ejecutar, daemon=True)

    hilo.start()

    print("Scheduler iniciado.")
