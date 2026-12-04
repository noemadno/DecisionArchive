from django.db import models


class Decision(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "در انتظار"
        COMPLETED = "completed", "انجام شده"
        NOT_COMPLETED = "not_completed", "انجام نشده"

    title = models.CharField(
        max_length=200,
        verbose_name="عنوان تصمیم"
    )

    description = models.TextField(
        verbose_name="چرا این تصمیم رو گرفتم؟"
    )

    decision_date = models.DateField(
        verbose_name="چه تاریخی تصمیم گرفتم؟"
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="وضعیت تصمیم"
    )

    outcome_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="چه تاریخی نتیجه مشخص شد؟"
    )

    success_result = models.TextField(
        blank=True,
        verbose_name="نتیجه این تصمیم چی شد؟"
    )

    failure_reason = models.TextField(
        blank=True,
        verbose_name="چرا این تصمیم انجام نشد؟"
    )

    class Meta:
        verbose_name = "تصمیم"
        verbose_name_plural = "تصمیم"
        ordering = ["-decision_date", "-id"]

    def __str__(self):
        return self.title