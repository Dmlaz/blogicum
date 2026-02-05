"""Файл-представление приложения Pages."""

from django.shortcuts import render


def about(request):
    """Функция представления страницы About."""
    template_name = 'pages/about.html'
    return render(request, template_name)


def rules(request):
    """Функция представления страницы Rules."""
    template_name = 'pages/rules.html'
    return render(request, template_name)
