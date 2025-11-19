from django.contrib import admin
from .models import VehicleUser
from .tasks import sync_vehicleuser_to_es
from .tasks import es,ES_INDEX

# Register your models here.
@admin.register(VehicleUser)
class vehicleUserAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'mobile_number', 'vehicle_number', 'created_at','sync_status')
    search_fields = ('name', 'email', 'mobile_number', 'vehicle_number')
    ordering = ('-created_at',)
    readonly_fields = ('created_at','sync_status')
    actions=['send_to_elasticsearch','sync_all_to_elasticsearch','delete_all_docs','delete_index_completely']


    def send_to_elasticsearch(self, request, queryset):
        for user in queryset:
            sync_vehicleuser_to_es.delay(user.id)  
        self.message_user(request, "Selected users are being added to Elasticsearch")
    def sync_all_to_elasticsearch(self, request,queryset):
        for user in VehicleUser.objects.all():
            sync_vehicleuser_to_es.delay(user.id)  
        self.message_user(request, "All users are being added to Elasticsearch")
    
    def delete_all_docs(self, request,queryset):
        es.delete_by_query(
            index=ES_INDEX,
            body={"query": {"match_all": {}}}
        )
        VehicleUser.objects.update(sync_status="not synced")
    def delete_index_completely(self, request,queryset):
        if es.indices.exists(index=ES_INDEX):
            es.indices.delete(index=ES_INDEX)
        VehicleUser.objects.update(sync_status="index not created")
    delete_index_completely.requires_queryset = False
    send_to_elasticsearch.short_description = "sync selected users to Elasticsearch"
    sync_all_to_elasticsearch.short_description = "sync all users to Elasticsearch"
    sync_all_to_elasticsearch.requires_queryset = False
    sync_all_to_elasticsearch.allowed_permissions = ('change',)
    delete_all_docs.short_description = "delete all documents from Elasticsearch index"
    delete_all_docs.requires_queryset = False
    delete_index_completely.short_description = "delete Elasticsearch index completely"
    

    

