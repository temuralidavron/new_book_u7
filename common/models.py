from django.db import models


class DeleteModel(models.Manager):

    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)
    is_deleted = models.BooleanField(default=False)

    objects = DeleteModel()
    new = models.Manager()

    class Meta:
        abstract = True
        ordering = ["-updated_at"]


    def delete(self, *args, **kwargs):
        self.is_deleted = True
        self.save(*args, **kwargs)




