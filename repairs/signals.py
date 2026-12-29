from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Repair, RepairStatusHistory


@receiver(post_save, sender=Repair)
def create_repair_status_history(sender, instance, created, **kwargs):
    if created:
        RepairStatusHistory.objects.create(
            repair=instance,
            status=instance.status,
            updated_by=instance.product.owner,
            notes="Repair request submitted."
        )