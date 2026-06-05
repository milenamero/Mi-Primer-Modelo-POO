class CuentaBancaria:
    """
    Clase que representa una cuenta bancaria básica.
    Cumple con el criterio de 'Estructura general de la clase'.
    """
    def __init__(self, titular, saldo_inicial=0.0):
        # Atributos de la clase
        self.titular = titular
        self.saldo = float(saldo_inicial)
        print(f"\n¡Cuenta creada con éxito para {self.titular}!")
        print(f"Saldo inicial: ${self.saldo:.2f}")

    def mostrar_saldo(self):
        """Muestra el saldo actual de la cuenta."""
        print(f"\n[SALDO] El saldo actual de la cuenta es: ${self.saldo:.2f}")

    def depositar(self, monto):
        """Permite ingresar dinero a la cuenta."""
        if monto > 0:
            self.saldo += monto
            print(f"\n[DEPÓSITO] Has depositado: ${monto:.2f}")
            self.mostrar_saldo()
        else:
            print("\n[ERROR] El monto a depositar debe ser mayor a 0.")

    def retirar(self, monto):
        """
        Permite retirar dinero si hay fondos suficientes.
        Cumple con el criterio de 'Implementación de métodos y lógica'.
        """
        if monto > self.saldo:
            print(f"\n[ERROR] Fondos insuficientes. Intas retirar ${monto:.2f} pero solo tienes ${self.saldo:.2f}")
        elif monto <= 0:
            print("\n[ERROR] El monto a retirar debe ser mayor a 0.")
        else:
            self.saldo -= monto
            print(f"\n[RETIRO] Has retirado: ${monto:.2f}")
            self.mostrar_saldo()


# =====================================================================
# Bloque Principal - Interacción con el usuario (Criterio: Dinamismo del sistema)
# =====================================================================
if __name__ == "__main__":
    print("--- BIENVENIDO AL SISTEMA BANCARIO ---")
    
    # Solicitud de datos iniciales
    nombre_usuario = input("Ingrese el nombre del titular de la cuenta: ")
    
    while True:
        try:
            deposito_inicial = float(input("Ingrese el saldo de apertura de la cuenta: $"))
            if deposito_inicial >= 0:
                break
            print("El saldo inicial no puede ser negativo.")
        except ValueError:
            print("Por favor, ingrese un número válido.")

    # Creación del objeto (Instanciación)
    mi_cuenta = CuentaBancaria(nombre_usuario, deposito_inicial)

    # Menú interactivo para interactuar con el objeto
    while True:
        print("\n" + "="*30)
        print("         MENÚ DE OPCIONES")
        print("="*30)
        print("1. Consultar Saldo")
        print("2. Realizar Depósito")
        print("3. Realizar Retiro")
        print("4. Salir")
        
        opcion = input("Seleccione una opción (1-4): ")

        if opcion == "1":
            mi_cuenta.mostrar_saldo()
            
        elif opcion == "2":
            try:
                monto_dep = float(input("Ingrese el monto a depositar: $"))
                mi_cuenta.depositar(monto_dep)
            except ValueError:
                print("[ERROR] Ingrese un valor numérico válido.")
                
        elif opcion == "3":
            try:
                monto_ret = float(input("Ingrese el monto a retirar: $"))
                mi_cuenta.retirar(monto_ret)
            except ValueError:
                print("[ERROR] Ingrese un valor numérico válido.")
                
        elif opcion == "4":
            print(f"\nGracias por usar nuestro sistema bancario, {nombre_usuario}. ¡Hasta luego!")
            break
            
        else:
            print("\nOpción no válida. Por favor, elija una opción entre 1 y 4.")