from django.contrib import admin

from .models import (
    RepositorySubject,
    RepositoryMaterial
)


admin.site.register(RepositorySubject)
admin.site.register(RepositoryMaterial)