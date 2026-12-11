"""
Views: each function handles one page.
It grabs data from the database and hands it to a template.
"""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import ContactMessage, Experience, Project, Skill


def home(request):
    featured = Project.objects.filter(featured=True)[:3]
    return render(request, "portfolio/home.html", {
        "featured": featured,
        "project_count": Project.objects.count(),
    })


def about(request):
    return render(request, "portfolio/about.html")


def project_list(request):
    projects = Project.objects.all()
    return render(request, "portfolio/project_list.html", {"projects": projects})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    # Previous and next links so visitors can click through every project
    all_projects = list(Project.objects.all())
    index = all_projects.index(project)
    previous_project = all_projects[index - 1] if index > 0 else None
    next_project = all_projects[index + 1] if index < len(all_projects) - 1 else None
    return render(request, "portfolio/project_detail.html", {
        "project": project,
        "previous_project": previous_project,
        "next_project": next_project,
    })


def skills(request):
    # Group skills by category so the page can show one card per group
    grouped = {}
    for skill in Skill.objects.all():
        grouped.setdefault(skill.category, []).append(skill)
    return render(request, "portfolio/skills.html", {"grouped_skills": grouped})


def resume(request):
    return render(request, "portfolio/resume.html", {
        "education": Experience.objects.filter(kind="education"),
        "work": Experience.objects.filter(kind="work"),
        "leadership": Experience.objects.filter(kind="leadership"),
        "skills": Skill.objects.all(),
    })


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your message was sent.")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "portfolio/contact.html", {"form": form})


@login_required
def inbox(request):
    """Only you (logged in) can see messages people send from the Contact page."""
    return render(request, "portfolio/inbox.html", {
        "contact_messages": ContactMessage.objects.all(),
    })
