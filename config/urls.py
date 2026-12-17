
from django.contrib import admin
from django.urls import path

from mexa.views import city_page,  problem_create

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", city_page, {"page": "dashboard"}, name="dashboard"),

    path("problems/", city_page, {"page": "problems"}, name="problem_list"),

    path("report/", problem_create, name="problem_report"),

    path(
        "problems/<int:problem_id>/",
        city_page,
        {"page": "problem_detail"},
        name="problem_detail",
    ),
]
