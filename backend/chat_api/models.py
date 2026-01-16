from django.db import models

class Chat(models.Model):
    class Meta:
        verbose_name = 'Чат'
        verbose_name_plural = 'Чаты'

    title = models.CharField(verbose_name='Название', max_length=200)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    def __str__(self):
        return f"{self.title} от {self.created_at.strftime('%d.%m.%Y')}"
    

class Message(models.Model):
    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'

    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, verbose_name='Чат') # префикс _id будет автоматически проставлен в базе
    text = models.TextField(verbose_name='Текст', max_length=5000)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    def __str__(self):
        return f"{self.chat} -> {self.text[:30] + '...' if len(self.text) > 30 else self.text}"
    

class ShowMigrations(models.Model):
    class Meta:
        verbose_name = 'Test'
        verbose_name_plural = 'Test'
    
    name = models.TextField(max_length=100)
