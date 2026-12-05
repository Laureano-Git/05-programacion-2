from django.db import models
from django.utils import timezone

# Create your models here.
class Rutina(models.Model):
    """"
    Entidad que representa a la rutina de ejercicios del gimnasio.
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la rutina")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción de la rutina")
    fecha =  models.DateField(auto_now=True, default = timezone.now, verbose_name="Fecha de creación")
    dificultad = models.CharField(
        max_length=50,
        choices=[
            ('Principiante', 'Principiante'),
            ('Intermedio', 'Intermedio'),
            ('Avanzado', 'Avanzado')
        ],
        default='Principiante',
        verbose_name="Nivel de dificultad"
    )
    class Meta:
        verbose_name = "Rutina"
        verbose_name_plural = "Rutinas"

    def __str__(self):
        return f"{self.nombre} - {self.dificultad}"

class Ejercicio(models.Model):
    """
    Entidad que representa a un ejercicio dentro de una rutina.
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre del ejercicio")
    gif = models.ImageField(upload_to='ejercicios/', blank=True, null=True, verbose_name="GIF del ejercicio")
    detalles = models.ManyToManyField(DetalleRutina, through='DetalleRutina')
    grupo = models.ForeignKey(GrupoMuscular, on_delete=models.CASCADE)
    class Meta:
        verbose_name = "Ejercicio"
        verbose_name_plural = "Ejercicios"

    def __str__(self):
        return self.nombre

class GrupoMuscular(models.Model):
    """
    Entidad que representa a un grupo muscular.
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre del grupo muscular")
    class Meta:
        verbose_name = "Grupo Muscular"
        verbose_name_plural = "Grupos Musculares"

    def __str__(self):
        return self.nombre

class DetalleRutina(models.Model):
    """
    Entidad que representa el detalle de una rutina, relacionando ejercicios con rutinas.
    """
    dia = models.CharField(max_length=20, verbose_name="Dia de la semana")
    serie = models.CharField(max_length=20, verbose_name="Series")
    repeticion = models.CharField(max_length=20, verbose_name="Repeticiones")
    peso = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Peso (kg)")
    rutina = models.ForeignKey(Rutina, on_delete=models.CASCADE)
    ejercicio = models.ForeignKey(Ejercicio, on_delete=models.CASCADE)

    class Meta:
        verbose_name = "Detalle de Rutina"
        verbose_name_plural = "Detalles de Rutinas"

    def __str__(self):
        return f"{self.rutina.nombre} - {self.ejercicio.nombre} (Día: {self.dia})"