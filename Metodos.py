from functools import reduce

class Metodos:
    def __init__(self):
        self.estudiante = ()
        self.calificacion = ()

    def ingresar(self, estudiante, calificacion):
        self.estudiante = self.estudiante + (estudiante,)
        self.calificacion = self.calificacion + (calificacion,)

    def esta_vacia(self):
        return len(self.estudiante) == 0
    
    # USO DE ZIP  PARA COMBIAR ESTUDIANTES CON SU CALIFICACION
    def combinar_zip(self):
        return tuple(zip(self.estudiante, self.calificacion))

    #USO DE MAP PARA REDONDEAR LAS CALIFICACIONES
    def redondear_map(self):
        return tuple(map(lambda x: round(x), self.calificacion))

    # USO DE ZIP PARA COMBINAR ESTUDIANTES CON SU CALIFICACION REDONDEADA
    def combinar_redondeado_zip(self):
        return tuple(zip(self.estudiante, self.redondear_map()))

    # USO DE FILTER PARA FILTRAR LOS APROBADOS
    def aprobados_filter(self):
        return tuple(filter(lambda registro: registro[1] >= 7, self.combinar_zip()))
    
    # USO DE FILTER PARA FILTRAR LOS REPROBADOS
    def reprobados_filter(self):
        return tuple(filter(lambda registro: registro[1] < 7, self.combinar_zip()))

    # USO DE REDUCE PARA EL PROMEDIO
    def promedio_reduce(self):
        suma = reduce(lambda x, y: x + y, self.calificacion)
        return suma / len(self.calificacion)

    # USO DE REDUCE PARA LA NOTA MAS ALTA
    def nota_maxima_reduce(self):
        return reduce(lambda x, y: x if x > y else y, self.calificacion)

    # USO DE REDUCE PARA LA NOTA MAS BAJA
    def nota_menor_reduce(self):
        return reduce(lambda x, y: x if x < y else y, self.calificacion)


