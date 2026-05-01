from django.db import models

class Mahsulot(models.Model):
    nomi = models.CharField(max_length=255, blank=True, null=True)
    opisaniya = models.TextField()
    narx = models.DecimalField(max_digits=10, decimal_places=2)
    eski_narx = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    oylik_tolov = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    rasm = models.ImageField(upload_to='products/')
    reyting = models.FloatField(default=0)
    sharhlar_soni = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return self.nomi or self.opisaniya[:20] if self.opisaniya else f"Mahsulot #{self.id}"
    
class Savat(models.Model):
    mahsulot = models.ForeignKey(Mahsulot, on_delete=models.CASCADE)
    miqdor = models.PositiveIntegerField(default=1)
    session_key = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.mahsulot.opisaniya} - {self.miqdor}"