class Usuario:
    def __init__(self, nombre, email):
        self.nombre = nombre.strip().title()
        self.email = email.lower()

    def __str__(self):
        return f"{self.nombre} ({self.email})"