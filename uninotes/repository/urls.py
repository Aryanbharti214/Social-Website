from django.urls import path

from .views import repository_home,semester_view,subject_view,material_list,upload_material,download_material

urlpatterns = [

    path('',repository_home,name='repository_home'),
    path('upload/',upload_material,name='upload_material'),
    path('materials/<int:subject_id>/',material_list,name='material_list'),
    path('<str:branch>/<int:semester>/',subject_view,name='subject_view'),
    path('<str:branch>/',semester_view,name='semester_view'),
    path('download/<int:material_id>/',download_material,name='download_material'),
]