from django.db import models

# Create your models here.

class Agenda(models.Model):
    nome = models.CharField(max_length=200)
    numero = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.nome} | {self.numero}'
    

    @classmethod
    def novo(cls, nome, numero):
        return cls.objects.create(nome=nome, numero=numero)
    
    @classmethod
    def deletar(cls, id):
        return cls.objects.filter(id=id).delete()
    
    @classmethod
    def listar(cls):
        return cls.objects.all()
    
    @classmethod
    def editar(cls, nome, numero, id):
        return Agenda.objects.filter(id=id).update(nome=nome, numero=numero)