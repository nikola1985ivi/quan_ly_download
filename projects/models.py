# from django.db import models

# # Create your models here.
# import uuid
# from django.db import models

# from django.urls import reverse

# def upload_path(instance, filename):
#     return f"tools/{uuid.uuid4().hex}_{filename}"

# class SoftwareProject(models.Model):
#     name = models.CharField(max_length=255)
#     file = models.FileField(upload_to=upload_path)
#     size_mb = models.FloatField(blank=True, null=True)
#     download_uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
#     url_status = models.BooleanField(default=True)
#     uploaded_at = models.DateTimeField(auto_now_add=True)

#     def get_download_url(self):
#         return f"/download/{self.download_uuid}/"

#     def filename(self):
#         return self.file.name.split('/')[-1]
    
#     def get_download_url(self):
#         return reverse('download_file', args=[str(self.download_uuid)])
    



import uuid
from django.db import models
from django.urls import reverse

def upload_path(instance, filename):
    return f"tools/{uuid.uuid4().hex}_{filename}"

class SoftwareProject(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to=upload_path)
    original_filename = models.CharField(max_length=255, blank=True)
    size_mb = models.FloatField(blank=True, null=True)
    download_uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    url_status = models.BooleanField(default=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.file and not self.original_filename:
            self.original_filename = self.file.name.split('/')[-1].split('_', 1)[-1]
        super().save(*args, **kwargs)

    def get_download_url(self):
        return reverse('download_file', args=[str(self.download_uuid)])

    def filename(self):
        return self.original_filename
