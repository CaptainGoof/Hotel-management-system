from django.db import models

# Create your models here.
class Biodata(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField(max_length=3)
    address = models.CharField(max_length=200, null=True)
class Item(models.Model):
    name = models.CharField(max_length=50)
    bio = models.ForeignKey(Biodata,on_delete=models.CASCADE)
class Cart(models.Model):
    bio = models.ForeignKey(Biodata,on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    qty = models.CharField(max_length=10)
    price = models.DecimalField(max_digits=10, decimal_places=2)

class nysc_biodata(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    gender = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    bat = models.CharField(max_length=30)
class nysc_bankAccount(models.Model):
    account_owner = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    bank_details = models.CharField(max_length=50)
    bvn = models.IntegerField(max_length=11)
    nin = models.ForeignKey(nysc_biodata, on_delete=models.CASCADE)
class social_handles(models.Model):
    x = models.CharField(max_length=50)
    twitter = models.CharField(max_length=50)
    instagram = models.CharField(max_length=50)
    linkedin = models.ForeignKey(nysc_biodata, on_delete=models.CASCADE)
    facebook = models.ForeignKey(nysc_bankAccount, on_delete=models.CASCADE)
class nysc_eduBackground(models.Model):
    pc = models.CharField(max_length=50)
    sc = models.CharField(max_length=50)
    bsc = models.ForeignKey(nysc_biodata, on_delete=models.CASCADE)
    msc = models.ForeignKey(nysc_bankAccount, on_delete=models.CASCADE)
    phd = models.ForeignKey(social_handles, on_delete=models.CASCADE)
class batch(models.Model):
    no = models.IntegerField()
    year = models.ForeignKey(nysc_biodata, on_delete=models.CASCADE,max_length=50)
    batch_no = models.ForeignKey(nysc_bankAccount, on_delete=models.CASCADE)
    batch_info = models.ForeignKey(social_handles, on_delete=models.CASCADE)
    batch_cord = models.ForeignKey(nysc_eduBackground, on_delete=models.CASCADE)