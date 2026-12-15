from django.db import models


class Pemain(models.Model):
    nama = models.CharField(max_length=50, unique=True)
    saldo = models.IntegerField(default=1000)

    def __str__(self):
        return f"{self.nama} (Rp {self.saldo:,})"


class RiwayatRonde(models.Model):
    pemain = models.ForeignKey(Pemain, on_delete=models.CASCADE)
    taruhan = models.IntegerField()
    hasil = models.CharField(max_length=10)
    waktu = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pemain.nama} - {self.hasil} (Rp {self.taruhan:,})"
