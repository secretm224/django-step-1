from django.shortcuts import render
from django.conf import settings
import os


def home(request):
    context = {
        'environment': os.getenv('ENVIRONMENT', 'dev'),
        'debug': settings.DEBUG
    }
    return render(request, 'main/home.html', context)


def about(request):
    context = {
        'environment': os.getenv('ENVIRONMENT', 'dev')
    }
    return render(request, 'main/about.html', context)


def detail(request):
    context = {
        'title': '상세보기 - My Django App',
        'item_name': '테스트 항목',
        'description': '이것은 상세 페이지 테스트입니다.'
    }
    return render(request, 'main/detail.html', context)
