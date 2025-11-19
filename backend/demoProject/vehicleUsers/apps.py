from django.apps import AppConfig


class VehicleusersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'vehicleUsers'
    def ready(self):
        import vehicleUsers.signals
