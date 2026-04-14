from django.contrib import admin
from .models import ConflictClass, Client, Case, LawyerAccess

admin.site.register(ConflictClass)
admin.site.register(Client)
admin.site.register(Case)
admin.site.register(LawyerAccess)
