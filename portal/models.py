from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    class Role(models.TextChoices):
        EMPLOYEE = 'EMPLOYEE', _('Employee')
        PANEL_MEMBER = 'PANEL_MEMBER', _('Panel Member')
        ADMIN = 'ADMIN', _('Admin')

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.EMPLOYEE,
    )
    # We keep username as the unique identifier for auth simplicity in Django, 
    # but email is also required.

class Idea(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'DRAFT', _('Draft')
        SUBMITTED = 'SUBMITTED', _('Submitted')
        UNDER_REVIEW = 'UNDER_REVIEW', _('Under Review')
        RECOGNIZED = 'RECOGNIZED', _('Recognized')

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100)
    impact = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
    )
    submitter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ideas')
    created_at = models.DateTimeField(auto_now_add=True)
    final_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.title

class Evaluation(models.Model):
    idea = models.ForeignKey(Idea, on_delete=models.CASCADE, related_name='evaluations')
    evaluator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='evaluations')
    
    feasibility = models.IntegerField()
    impact = models.IntegerField()
    innovation = models.IntegerField()
    comments = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('idea', 'evaluator')

class WebhookLog(models.Model):
    idea = models.ForeignKey(Idea, on_delete=models.CASCADE)
    payload = models.JSONField()
    status_code = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)