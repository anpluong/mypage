from django.db import models

class StateFormat(models.Model):
    state_code = models.CharField(max_length=2, unique=True)
    xid_format = models.CharField(max_length=50)

    def __str__(self):
        return self.state_code
    