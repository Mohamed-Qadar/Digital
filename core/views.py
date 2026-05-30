from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Project, Service, SiteSettings


def home(request):
    site = SiteSettings.load()
    services = Service.objects.all()[:3]
    featured_projects = Project.objects.filter(is_featured=True)[:3]
    return render(request, 'core/home.html', {
        'services': services,
        'featured_projects': featured_projects,
        'site': site,
    })


def about(request):
    site = SiteSettings.load()
    all_services = Service.objects.all()
    return render(request, 'core/about.html', {
        'site': site,
        'services': all_services,
    })


def services(request):
    all_services = Service.objects.all()
    return render(request, 'core/services.html', {'services': all_services})


def project_list(request):
    projects = Project.objects.all()
    return render(request, 'core/projects.html', {'projects': projects})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    related = Project.objects.exclude(pk=project.pk)[:3]
    return render(request, 'core/project_detail.html', {
        'project': project,
        'related_projects': related,
    })


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Thank you! Your message has been sent. We will get back to you soon.',
            )
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'core/contact.html', {'form': form})
