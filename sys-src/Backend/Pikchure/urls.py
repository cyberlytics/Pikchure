from django.urls import re_path
from . import views

urlpatterns = [
    # re_path("", views.SvelteView.as_view(), name="Svelte"),
    re_path("", views.SvelteView.as_view(), name="Svelte"),
]