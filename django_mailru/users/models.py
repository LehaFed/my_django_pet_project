from django.db import models

# Create your models here.
class Users(models.Model):
    name = models.CharField(max_length=20, verbose_name="Имя")
    lastname = models.CharField(max_length=20, verbose_name="Фамилия")
    birthday = models.DateField(verbose_name="День Рождения")

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return self.name
    
