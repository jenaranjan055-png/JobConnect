# Generated for JobConnect starter project.
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
import django.utils.timezone

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("role", models.CharField(choices=[("seeker", "Job seeker"), ("employer", "Employer")], default="seeker", max_length=12)),
                ("phone", models.CharField(blank=True, max_length=30)),
                ("city", models.CharField(blank=True, max_length=100)),
                ("headline", models.CharField(blank=True, max_length=180)),
                ("skills", models.CharField(blank=True, max_length=500)),
                ("resume", models.FileField(blank=True, upload_to="private-resume-uploads/")),
                ("company_name", models.CharField(blank=True, max_length=180)),
                ("company_website", models.URLField(blank=True)),
                ("company_description", models.TextField(blank=True)),
                ("employer_verified", models.BooleanField(default=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="profile", to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name="Job",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=180)),
                ("company", models.CharField(max_length=180)),
                ("category", models.CharField(blank=True, max_length=100)),
                ("location", models.CharField(max_length=160)),
                ("job_type", models.CharField(choices=[("Full-time","Full-time"),("Part-time","Part-time"),("Internship","Internship"),("Contract","Contract")], default="Full-time", max_length=20)),
                ("work_mode", models.CharField(choices=[("Remote","Remote"),("Hybrid","Hybrid"),("On-site","On-site")], default="On-site", max_length=12)),
                ("experience", models.CharField(choices=[("Fresher","Fresher"),("Entry level","Entry level"),("Mid level","Mid level"),("Senior","Senior")], default="Entry level", max_length=20)),
                ("salary_min", models.PositiveIntegerField(blank=True, help_text="Annual salary in INR, optional", null=True)),
                ("salary_max", models.PositiveIntegerField(blank=True, help_text="Annual salary in INR, optional", null=True)),
                ("description", models.TextField()),
                ("responsibilities", models.TextField(blank=True)),
                ("requirements", models.TextField(blank=True)),
                ("skills", models.CharField(blank=True, max_length=500)),
                ("application_url", models.URLField(blank=True)),
                ("deadline", models.DateField(blank=True, null=True)),
                ("is_demo", models.BooleanField(default=False)),
                ("is_approved", models.BooleanField(default=False)),
                ("is_active", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(default=django.utils.timezone.now)),
                ("employer", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="posted_jobs", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering":["-created_at"]},
        ),
        migrations.CreateModel(
            name="Application",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("cover_note", models.TextField(blank=True, max_length=3000)),
                ("status", models.CharField(choices=[("Applied","Applied"),("Under review","Under review"),("Shortlisted","Shortlisted"),("Interview","Interview"),("Selected","Selected"),("Rejected","Rejected"),("Withdrawn","Withdrawn")], default="Applied", max_length=20)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("applicant", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="applications", to=settings.AUTH_USER_MODEL)),
                ("job", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="applications", to="portal.job")),
            ],
        ),
        migrations.CreateModel(
            name="SavedJob",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("job", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="saved_by", to="portal.job")),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="saved_jobs", to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.AddConstraint(model_name="application", constraint=models.UniqueConstraint(fields=("job","applicant"), name="unique_application_per_job")),
        migrations.AddConstraint(model_name="savedjob", constraint=models.UniqueConstraint(fields=("user","job"), name="unique_saved_job")),
    ]
