from django.db import models
from .base_model import BaseModel
from .type import Type
from .status import Status
from .validators import NoUpperCaseValidator,MinWordsValidators

class Issue(BaseModel):
    summary = models.CharField(
        max_length=300,
        verbose_name="краткое описание",
        validators=[NoUpperCaseValidator(1)]
    )
    description = models.TextField(
        null=True,
        blank=True,
        verbose_name="полное описание",
        validators=[MinWordsValidators(5)]
    )
    status = models.ForeignKey(Status, on_delete=models.PROTECT, verbose_name="статус")
    types = models.ManyToManyField(Type, verbose_name="типы", blank=True, related_name="issues")

    def __str__(self):
        return self.summary

    class Meta:
        verbose_name = "задача"
        verbose_name_plural = "задачи"

