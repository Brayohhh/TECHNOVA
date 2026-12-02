
from django.shortcuts import render
from .models import Project


def project_list(request):
    projects = Project.objects.all()

    category = request.GET.get('category')

    if category:
        projects = projects.filter(category__icontains=category)

    return render(request, 'projects/project_list.html', {
        'projects': projects
    })
