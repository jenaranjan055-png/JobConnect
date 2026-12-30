from django.contrib import admin
from .models import Profile, Job, Application, SavedJob

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user","role","company_name","employer_verified","created_at")
    list_filter = ("role","employer_verified")
    search_fields = ("user__username","user__email","company_name")

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title","company","location","is_approved","is_active","is_demo","created_at")
    list_filter = ("is_approved","is_active","is_demo","job_type","work_mode")
    search_fields = ("title","company","location","description")
    actions = ["approve_jobs"]
    @admin.action(description="Approve selected jobs")
    def approve_jobs(self, request, queryset):
        queryset.update(is_approved=True)

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("job","applicant","status","created_at")
    list_filter = ("status",)
    search_fields = ("job__title","applicant__username")

admin.site.register(SavedJob)
admin.site.site_header = "JobConnect administration"
