from django.db import models

# Create your models here.
class Item(models.Model):
    item_name = models.CharField(max_length=100)
    item_type = models.CharField(max_length=100)
    item_description = models.TextField()
    item_rank = models.CharField(max_length=100)
    item_cost = models.IntegerField(default=0)

    def __str__(self):
        return self.item_name

#class Material(models.Model):
#    pass


#class shard(models.Model):
#    pass

class Inventory(models.Model):
    profile = models.ForeignKey("account.Profile", on_delete=models.CASCADE, related_name="inventory")
    item = models.ForeignKey(Item, on_delete=models.CASCADE)

    quantity = models.IntegerField(default=1)
    is_equipped = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.profile} - {self.item} x{self.quantity}"
