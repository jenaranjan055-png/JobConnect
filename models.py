from django.conf import settings
from django.db import models
from django.utils import timezone

class Profile(models.Model):
    ROLE_CHOICES = [("seeker", "Job seeker"), ("employer", "Employer")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    role = models.CharField(max_length=12, choices=ROLE_CHOICES, default="seeker")
    phone = models.CharField(max_length=30, blank=True)
    city = models.CharField(max_length=100, blank=True)
    headline = models.CharField(max_length=180, blank=True)
    skills = models.CharField(max_length=500, blank=True)
    resume = models.FileField(upload_to="private-resume-uploads/", blank=True)
    company_name = models.CharField(max_length=180, blank=True)
    company_website = models.URLField(blank=True)
    company_description = models.TextField(blank=True)
    employer_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

class Job(models.Model):
    TYPE_CHOICES = [("Full-time","Full-time"),("Part-time","Part-time"),("Internship","Internship"),("Contract","Contract")]
    MODE_CHOICES = [("Remote","Remote"),("Hybrid","Hybrid"),("On-site","On-site")]
    LEVEL_CHOICES = [("Fresher","Fresher"),("Entry level","Entry level"),("Mid level","Mid level"),("Senior","Senior")]
    employer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posted_jobs")
    title = models.CharField(max_length=180)
    company = models.CharField(max_length=180)
    category = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=160)
    job_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default="Full-time")
    work_mode = models.CharField(max_length=12, choices=MODE_CHOICES, default="On-site")
    experience = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="Entry level")
    salary_min = models.PositiveIntegerField(null=True, blank=True, help_text="Annual salary in INR, optional")
    salary_max = models.PositiveIntegerField(null=True, blank=True, help_text="Annual salary in INR, optional")
    description = models.TextField()
    responsibilities = models.TextField(blank=True)
    requirements = models.TextField(blank=True)
    skills = models.CharField(max_length=500, blank=True)
    application_url = models.URLField(blank=True)
    deadline = models.DateField(null=True, blank=True)
    is_demo = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    @property
    def salary_display(self):
        if self.salary_min and self.salary_max:
            return f"₹{self.salary_min:,}–₹{self.salary_max:,} / year"
        if self.salary_min:
            return f"From ₹{self.salary_min:,} / year"
        return "Salary not disclosed"

class Application(models.Model):
    STATUS_CHOICES = [
        ("Applied","Applied"),("Under review","Under review"),("Shortlisted","Shortlisted"),
        ("Interview","Interview"),("Selected","Selected"),("Rejected","Rejected"),("Withdrawn","Withdrawn")
    ]
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    applicant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="applications")
    cover_note = models.TextField(blank=True, max_length=3000)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Applied")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["job","applicant"], name="unique_application_per_job")]

    def __str__(self):
        return f"{self.applicant} → {self.job}"

class SavedJob(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="saved_jobs")
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="saved_by")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["user","job"], name="unique_saved_job")]
