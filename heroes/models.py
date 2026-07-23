from django.db import models

# Create your models here.
class Hero(models.Model):
    hero_name = models.CharField(max_length=100 ,unique=True)
    rarity = models.CharField(max_length=50)  # LSSR, SSR, SR, R
    faction = models.CharField(max_length=50)
    description = models.TextField()
    base_attack = models.IntegerField(default=0)
    base_hp = models.IntegerField(default=0)
    profession = models.CharField(max_length=50)

    def __str__(self):
        return self.hero_name
    

class PlayerHero(models.Model):
    profile = models.ForeignKey(
        "account.Profile",
        on_delete=models.CASCADE,
        related_name="heroes"
    )

    hero = models.ForeignKey(
        Hero,
        on_delete=models.CASCADE
    )

    level = models.IntegerField(default=1)
    experience = models.IntegerField(default=0)

    star_rank = models.IntegerField(default=1)

    skin1_unlocked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.profile} - {self.hero}"    
    


class Goddess(models.Model):
    goddess_name = models.CharField(max_length=100,unqiue=True)
    rarity = models.CharField(max_length=50) #legend, epic, rare
    description = models.TextField()
    base_htp  = models.IntegerField(default=0)
    base_attack  = models.IntegerField(default=0)




class PlayerGoddess(models.Model):
    profile =  models.ForeignKey(
        "account.Profile",
        on_delete=models.CASCADE,
        related_name="heroes"
    )

    goddess = models.ForeignKey(
            Goddess,
            on_delete=models.CASCADE
        )

    level = models.IntegerField(default=1)
    experience = models.IntegerField(default=0)
    star_rank = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.profile} - {self.goddess}"

    

class Equipment(models.Model):
    base_atk = models.IntegerField(default=0)
    base_hp = models.IntegerField(default=0)
    base_pdef = models.IntegerField(default=0)
    base_mdef= models.IntegerField(default=0)


class PlayerEquipment(models.Model):
    profile = models.ForeignKey(
        "account.profile",
        on_delete=models.CASCADE,
        related_name="heroes"
    )

    Equipment_name = models.CharField(max_length=100)
    description = models.TextField()
    equipment  = models.ForeignKey(
        Equipment,
        on_delete=models.CASCADE
    )
    weapon_rarity =  models.CharField(max_length=50)
    level = models.IntegerField(default=1)
    runic_engraving = models.CharField(default=1)

    def __str__(self):
        return f"{self.profile} - {self.Equipment_name}"
