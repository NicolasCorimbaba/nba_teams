from django.db import models


class Time(models.Model):
    nome = models.CharField(max_length=100)
    sigla = models.CharField(max_length=3)
    cidade = models.CharField(max_length=100)
    conferencia = models.CharField(max_length=10)
    titulos = models.IntegerField()
    ano_fundacao = models.IntegerField()
    arena = models.CharField(max_length=100)

    def __str__(self):
        return self.nome