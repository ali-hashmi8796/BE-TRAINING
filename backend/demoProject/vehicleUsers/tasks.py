# vehicleUsers/tasks.py
from celery import shared_task
from elasticsearch import Elasticsearch
from .models import VehicleUser
# from ..demoProject import settings
from decouple import config

# Initialize Elasticsearch client
es = Elasticsearch(
    config("ES_URL"),  
    basic_auth=(config("ES_NAME"), config("ES_PASSWORD")),  
    verify_certs=False  
)
ES_INDEX = config("ES_INDEX")

@shared_task
def sync_vehicleuser_to_es(vehicleuser_id):
    """
    Task to add a VehicleUser record to Elasticsearch.
    """
    try:
        user = VehicleUser.objects.get(id=vehicleuser_id)
        doc = {
            "name": user.name,
            "email": user.email,
            "mobile_number": user.mobile_number,
            "vehicle_number": user.vehicle_number,
            "created_at": user.created_at.isoformat(),
        }
       



        # Index into ES
        es.index(index=ES_INDEX, id=user.id, document=doc)
        user.sync_status='synced'
        user.save(update_fields=['sync_status'])
        return f"VehicleUser {user.id} added to Elasticsearch"
    except VehicleUser.DoesNotExist:
        return f"VehicleUser {vehicleuser_id} does not exist"
    except Exception as e:
        return str(e)
@shared_task
def delete_vehicleuser_from_es(vehicleuser_id):
    try:
        es.delete(index=ES_INDEX, id=vehicleuser_id)
        return f"VehicleUser {vehicleuser_id} deleted from Elasticsearch"
    except Exception as e:
        return str(e)