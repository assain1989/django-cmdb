from django.db import models


class Host(models.Model):
    hostname = models.CharField(max_length=255, unique=True)
    ip = models.GenericIPAddressField(protocol='both', unpack_ipv4=True)
    cpu = models.CharField(max_length=255)
    mem = models.CharField(max_length=255)
    disk = models.CharField(max_length=255)
    desc = models.CharField(max_length=512, blank=True, null=True)

    def __str__(self):
        return self.hostname

    class Meta:
        verbose_name = "设备"
        verbose_name_plural = "设备列表"
