from django.urls import path

from . import views_awal, views_aksi

urlpatterns = [
    path("", views_awal.index, name="index"),
    path("taruhan/", views_awal.taruhan, name="taruhan"),
    path("main/", views_aksi.main, name="main"),
    path("aksi/hit/", views_aksi.hit, name="hit"),
    path("aksi/stand/", views_aksi.stand, name="stand"),
]