from django.contrib import admin, messages
from .models import City


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
  def changelist_view(self, request, extra_context = None):
    messages.info(request, 'سلام این یه متن تستی هست.')
    return super().changelist_view(request, extra_context)