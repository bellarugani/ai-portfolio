"""
Database tables for the portfolio.

Each class below becomes one table. Each field becomes one column.
You can add and edit all of this data in the Django admin at /admin.
"""

from django.db import models
from django.urls import reverse


class Project(models.Model):
    """One portfolio project. Each one gets its own detail page."""

    CATEGORY_CHOICES = [
        ("Conversational AI", "Conversational AI"),
        ("Intelligent Agents", "Intelligent Agents"),
        ("Business Process Automation", "Business Process Automation"),
        ("Multi Agent Systems", "Multi Agent Systems"),
        ("Generative AI and Media", "Generative AI and Media"),
        ("Machine Learning", "Machine Learning"),
        ("Web Development", "Web Development"),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, help_text="Short name used in the web address")
    summary = models.CharField(max_length=300, help_text="One sentence summary")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    business_problem = models.TextField()
    tools_used = models.CharField(max_length=400, help_text="Separate tools with commas")
    key_features = models.TextField(help_text="Put each feature on its own line")
    role = models.TextField(help_text="Your role and contribution")
    challenges = models.TextField(help_text="Biggest challenge")
    lessons_learned = models.TextField(help_text="What you learned")
    image = models.CharField(
        max_length=200,
        blank=True,
        help_text="Path inside the static folder, for example portfolio/img/ml.png",
    )
    image_caption = models.CharField(max_length=200, blank=True)
    video = models.CharField(
        max_length=200,
        blank=True,
        help_text="Optional video inside the static folder, for example portfolio/video/trailer.mp4",
    )
    extra_image = models.CharField(
        max_length=200,
        blank=True,
        help_text="Optional second visual shown lower on the page",
    )
    extra_image_caption = models.CharField(max_length=200, blank=True)
    github_link = models.URLField(blank=True)
    demo_link = models.URLField(blank=True)
    demo_label = models.CharField(max_length=50, blank=True, default="View Demo",
                                  help_text="Button text for the demo link")
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers show first")
    featured = models.BooleanField(default=False, help_text="Show on the home page")

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("project_detail", args=[self.slug])

    def tools_list(self):
        return [t.strip() for t in self.tools_used.split(",") if t.strip()]

    def features_list(self):
        return [f.strip() for f in self.key_features.splitlines() if f.strip()]

    def icon(self):
        """A Bootstrap icon name that matches the category, used when there is no image."""
        icons = {
            "Conversational AI": "bi-chat-heart",
            "Intelligent Agents": "bi-search-heart",
            "Business Process Automation": "bi-diagram-3",
            "Multi Agent Systems": "bi-people",
            "Generative AI and Media": "bi-film",
            "Machine Learning": "bi-graph-up",
            "Web Development": "bi-window-stack",
        }
        return icons.get(self.category, "bi-stars")


class Skill(models.Model):
    """A skill shown on the Skills page, grouped by category."""

    CATEGORY_CHOICES = [
        ("AI and Automation", "AI and Automation"),
        ("Programming and Data", "Programming and Data"),
        ("Web Development", "Web Development"),
        ("Marketing and Business", "Marketing and Business"),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.CharField(max_length=250, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["category", "order", "name"]

    def __str__(self):
        return self.name


class Experience(models.Model):
    """A line on the resume: education, work, or leadership."""

    KIND_CHOICES = [
        ("education", "Education"),
        ("work", "Experience"),
        ("leadership", "Leadership and Involvement"),
    ]

    kind = models.CharField(max_length=20, choices=KIND_CHOICES)
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    location = models.CharField(max_length=100, blank=True)
    dates = models.CharField(max_length=100, help_text="For example June 2026 to Present")
    details = models.TextField(blank=True, help_text="Put each bullet point on its own line")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.title}, {self.organization}"

    def details_list(self):
        return [d.strip() for d in self.details.splitlines() if d.strip()]


class ContactMessage(models.Model):
    """A message someone sends through the Contact page."""

    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name}: {self.subject}"
