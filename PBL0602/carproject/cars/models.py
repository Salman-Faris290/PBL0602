from django.db import models

class TBCarsWeb(models.Model):
    carname  = models.TextField()
    carbrand = models.TextField()
    carmodel = models.TextField()
    carprice = models.TextField()

    class Meta:
        db_table = 'tbcarsweb'  # pakai tabel yang sudah ada di carsweb.db

    def __str__(self):
        return self.carname
