from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Server(models.Model):
    name = models.CharField(max_length=100)
    region = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Profile(models.Model):  
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="profiles")
    server = models.ForeignKey(Server, on_delete=models.CASCADE, related_name="profiles")xx
    profile_name = models.CharField(max_length=50)
    user_level = models.IntegerField(default=1)
    coins = models.IntegerField(default=0)
    gem = models.IntegerField(default=0)
    user_xp = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.profile_name} ({self.server.name})"
    
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["server", "profile_name"], name="unique_profile_name_per_server")
        ]

class Gem(models.Model):
    owner = models.ForeignKey(Profile, on_delete=models.CASCADE)
    amount = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.owner} {self.amount}'

class Coin(models.Model):
    owner = models.ForeignKey(Profile, on_delete=models.CASCADE)
    amount = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.owner} {self.amount}'