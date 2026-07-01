# Patron Factory
class FabricaMascotas:
    def crear_perdida(self, nom, esp, raz, des, lat, lng):
        # Retorna nueva mascota
        return MascotaPerdida(nom, esp, raz, des, lat, lng)

class MascotaPerdida:
    def __init__(self, nom, esp, raz, des, lat, lng):
        # nombre
        self.nombre = nom
        # especie
        self.especie = esp
        # raza
        self.raza = raz
        # descripcion
        self.descripcion = des
        # latitud
        self.lat = lat
        # longitud
        self.lng = lng

# Patron Observer
class SistemaAlertas:
    def __init__(self):
        self.cuidadores = []

    def suscribir(self, cuidador):
        # Agrega a la lista
        self.cuidadores.append(cuidador)

    def notificar(self, mascota_nombre):
        # Itera los cuidadores
        for c in self.cuidadores:
            c.recibir_alerta(mascota_nombre)

class Cuidador:
    def __init__(self, nombre, rol, alertas):
        self.nombre = nombre
        self.rol = rol
        self.alertas = alertas

    def recibir_alerta(self, nombre_mascota):
        # Valida si quiere alertas
        if self.alertas == "Si":
            print("Alerta para " + self.nombre + ": " + nombre_mascota)

# Patron Facade
class FacadeMascotas:
    def __init__(self):
        self.fabrica = FabricaMascotas()
        self.alertas = SistemaAlertas()

    def agregar_cuidador(self, cuidador):
        self.alertas.suscribir(cuidador)

    def reportar_mascota(self, nom, esp, raz, des, lat, lng):
        # Crea mascota con factory
        mascota = self.fabrica.crear_perdida(nom, esp, raz, des, lat, lng)
        # Notifica a los suscritos
        self.alertas.notificar(nom)
        return mascota