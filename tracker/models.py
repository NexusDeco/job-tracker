from django.conf import settings
from django.db import models
from django.utils import timezone

class Company(models.Model):
    name = models.CharField(max_length=200, unique=True)
    website = models.URLField(blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "companies"

    def __str__(self):
        return self.name    


class Application(models.Model):
    class Status(models.TextChoices):
        SENT = "sent", "Отправлен"
        INTERVIEW = "interview", "Собеседование"
        OFFER = "offer", "Предложение"
        REJECTED = "rejected", "Отказ"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="applications",
    )    
    company = models.ForeignKey(
        Company,
        on_delete=models.PROTECT,
        related_name="applications",
    )
    position = models.CharField(max_length=200)
    vacancy_url = models.URLField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.SENT,
    )
    applied_on = models.DateField(default=timezone.localdate)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-applied_on", "-id"]

    def __str__(self):
        return f"{self.position} @ {self.company}"


class StatusChange(models.Model):
    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name="status_changes",
    )
    old_status = models.CharField(max_length=20, choices=Application.Status.choices)
    new_status = models.CharField(max_length=20, choices=Application.Status.choices)
    changed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-changed_at", "-id"]

    def __str__(self):
        return f"{self.application}: {self.old_status} -> {self.new_status}"