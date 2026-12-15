from django.http import Http404
from django.shortcuts import render


PAGE_TEMPLATES = {
    "dashboard": ("index.html", "Обзор города"),
    "problems": ("problems.html", "Проблемы города"),
    "report": ("report.html", "Новое обращение"),
    "problem_detail": ("problem_detail.html", "Детали обращения"),
}


def city_page(request, page="dashboard", problem_id=None):
    page_config = PAGE_TEMPLATES.get(page)
    if page_config is None:
        raise Http404

    template_name, page_title = page_config
    context = {"active_page": page, "page_title": page_title}
    if page == "problem_detail":
        context["problem_id"] = problem_id

    return render(request, template_name, context)
