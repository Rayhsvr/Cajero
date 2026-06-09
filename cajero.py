class Cajero:
    def __init__(self):
        # Solicitamos el saldo inicial con validación
        while True:
            try:
                inicial = float(input("Ingrese el saldo inicial (mínimo $1,000): "))
                if inicial >= 1000:
                    self.__saldo = inicial
                    break
                else:
                    print("El saldo debe ser al menos $1,000.")
            except ValueError:
                print("Por favor, ingrese una cantidad numérica válida.")

    def retirar(self):
        """Gestiona el proceso de retiro dentro del ciclo."""
        try:
            monto = float(input(f"\nSaldo actual: ${self.__saldo:.2f}. ¿Cuánto desea retirar?: "))
            
            if monto <= 0:
                print("La cantidad debe ser mayor a cero.")
            elif monto > self.__saldo:
                print("Error: Saldo insuficiente para esta operación.")
            else:
                self.__saldo -= monto
                print(f"Retiro exitoso. Restan: ${self.__saldo:.2f}")
        except ValueError:
            print("Error: Ingrese un valor numérico.")

    def esta_vacio(self):
        """Verifica si el saldo es cero para terminar el programa."""
        return self.__saldo <= 0

    def ejecutar(self):
        """Ciclo principal de funcionamiento."""
        print("\n--- BIENVENIDO AL SISTEMA BANCARIO ---")
        
        while not self.esta_vacio():
            self.retirar()
            
        print("\nSu saldo ha llegado a $0.00.")
        print("Gracias por utilizar nuestro servicio. ¡Hasta pronto!")

# --- Inicio del programa ---
mi_cajero = Cajero()
mi_cajero.ejecutar()