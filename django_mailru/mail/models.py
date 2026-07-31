from django.db import models
from users.models import Users
# Create your models here.

class Mails(models.Model):
    sender_id = models.ForeignKey(Users, on_delete=models.CASCADE, related_name="sender_id", verbose_name="Отправитель")
    recipient_id = models.ForeignKey(Users, on_delete=models.CASCADE, related_name="recipient_id", verbose_name="Получатель")
    title = models.CharField(max_length=40, verbose_name="Тема сообщения")
    text = models.TextField(verbose_name="Текст сообщения")
    date = models.DateField(verbose_name="Дата отправки", null=True)
    is_viewed = models.BooleanField(verbose_name="Прочитано", default=False)
    is_archive = models.BooleanField(verbose_name="В архиве", default=False)
    is_basket = models.BooleanField(verbose_name="В корзине", default=False)
    class Meta:
        verbose_name = "Письмо"
        verbose_name_plural = "Письма"

    def __str__(self):
        return self.title