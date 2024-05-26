from django.urls import re_path
from . import views

urlpatterns = [
    # re_path("", views.SvelteView.as_view(), name="Svelte"),
    re_path("", views.SvelteView.as_view(), name="Svelte"),
    re_path("api/model", views.RunModel.as_view(), name="RunModel"),
    re_path("api/modelmock", views.RunModel.as_view(), name="RunModel"),
]