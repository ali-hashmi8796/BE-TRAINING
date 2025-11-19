from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import VehicleUser
from .tasks import sync_vehicleuser_to_es, delete_vehicleuser_from_es
from .tasks import es, ES_INDEX

@receiver(post_save, sender=VehicleUser)
def handle_vehicleuser_save(sender, instance, created, **kwargs):
   
    try:
        sync_vehicleuser_to_es.delay(instance.id)
    except Exception as e:
        return str(e)
@receiver(post_delete, sender=VehicleUser)
def handle_vehicleuser_delete(sender, instance, **kwargs):
    try:
        delete_vehicleuser_from_es.delay(instance.id)
    except Exception as e:
        return str(e)   
