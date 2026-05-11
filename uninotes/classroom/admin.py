from django.contrib import admin

from .models import (
    Classroom,
    Subject,
    Branch,
    Semester
)


admin.site.register(Classroom)
admin.site.register(Subject)
admin.site.register(Branch)
admin.site.register(Semester)