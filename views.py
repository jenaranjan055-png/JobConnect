from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import RegisterForm, SeekerProfileForm, EmployerProfileForm, JobForm, ApplicationForm
from .models import Profile, Job, Application, SavedJob

def home(request):
    jobs = Job.objects.filter(is_active=True, is_approved=True)
    q = request.GET.get("q","").strip()
    location = request.GET.get("location","").strip()
    job_type = request.GET.get("type","")
    mode = request.GET.get("mode","")
    level = request.GET.get("level","")
    if q:
        jobs = jobs.filter(Q(title__icontains=q)|Q(company__icontains=q)|Q(category__icontains=q)|Q(skills__icontains=q))
    if location:
        jobs = jobs.filter(Q(location__icontains=location)|Q(work_mode="Remote"))
    if job_type: jobs = jobs.filter(job_type=job_type)
    if mode: jobs = jobs.filter(work_mode=mode)
    if level: jobs = jobs.filter(experience=level)
    return render(request,"portal/home.html",{"jobs":jobs,"q":q,"location":location,"type":job_type,"mode":mode,"level":level})

def job_detail(request,pk):
    job = get_object_or_404(Job,pk=pk,is_active=True,is_approved=True)
    already_applied = request.user.is_authenticated and Application.objects.filter(job=job,applicant=request.user).exists()
    saved = request.user.is_authenticated and SavedJob.objects.filter(job=job,user=request.user).exists()
    return render(request,"portal/job_detail.html",{"job":job,"already_applied":already_applied,"saved":saved,"form":ApplicationForm()})

def register(request):
    if request.user.is_authenticated: return redirect("dashboard")
    if request.method=="POST":
        form=RegisterForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            messages.success(request,"Your account has been created.")
            return redirect("dashboard")
    else: form=RegisterForm()
    return render(request,"portal/form_page.html",{"form":form,"title":"Create your JobConnect account","subtitle":"Join as a job seeker or employer."})

@login_required
def dashboard(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if profile.role=="employer":
        jobs=Job.objects.filter(employer=request.user)
        applications=Application.objects.filter(job__employer=request.user).select_related("job","applicant")
        return render(request,"portal/employer_dashboard.html",{"profile":profile,"jobs":jobs,"applications":applications})
    applications=Application.objects.filter(applicant=request.user).select_related("job")
    saved=SavedJob.objects.filter(user=request.user).select_related("job")
    return render(request,"portal/seeker_dashboard.html",{"profile":profile,"applications":applications,"saved":saved})

@login_required
def profile_edit(request):
    profile,_=Profile.objects.get_or_create(user=request.user)
    Form=EmployerProfileForm if profile.role=="employer" else SeekerProfileForm
    if request.method=="POST":
        form=Form(request.POST,request.FILES,instance=profile)
        if form.is_valid():
            form.save(); messages.success(request,"Profile updated."); return redirect("dashboard")
    else: form=Form(instance=profile)
    return render(request,"portal/form_page.html",{"form":form,"title":"Edit your profile","subtitle":"Keep your information up to date."})

@login_required
@require_POST
def apply_job(request,pk):
    job=get_object_or_404(Job,pk=pk,is_active=True,is_approved=True)
    profile,_=Profile.objects.get_or_create(user=request.user)
    if profile.role!="seeker": return HttpResponseForbidden("Only job seekers can apply.")
    form=ApplicationForm(request.POST)
    if form.is_valid():
        Application.objects.get_or_create(job=job,applicant=request.user,defaults={"cover_note":form.cleaned_data["cover_note"]})
        messages.success(request,"Application recorded in this JobConnect demo.")
    return redirect("job_detail",pk=pk)

@login_required
@require_POST
def save_job(request,pk):
    job=get_object_or_404(Job,pk=pk,is_active=True,is_approved=True)
    profile,_=Profile.objects.get_or_create(user=request.user)
    if profile.role!="seeker": return HttpResponseForbidden("Only job seekers can save jobs.")
    obj,_=SavedJob.objects.get_or_create(user=request.user,job=job)
    if request.POST.get("remove"): obj.delete()
    messages.success(request,"Saved jobs updated.")
    return redirect("job_detail", pk=pk)

@login_required
def job_create(request):
    profile,_=Profile.objects.get_or_create(user=request.user)
    if profile.role!="employer": return HttpResponseForbidden("Employer account required.")
    if request.method=="POST":
        form=JobForm(request.POST)
        if form.is_valid():
            job=form.save(commit=False); job.employer=request.user; job.is_approved=False; job.save()
            messages.success(request,"Job submitted for admin review before it appears publicly.")
            return redirect("dashboard")
    else: form=JobForm()
    return render(request,"portal/form_page.html",{"form":form,"title":"Post a job","subtitle":"Your listing will be reviewed before publication."})

@login_required
def job_edit(request,pk):
    job=get_object_or_404(Job,pk=pk,employer=request.user)
    if request.method=="POST":
        form=JobForm(request.POST,instance=job)
        if form.is_valid():
            job=form.save(commit=False); job.is_approved=False; job.save()
            messages.success(request,"Updated job submitted for review."); return redirect("dashboard")
    else: form=JobForm(instance=job)
    return render(request,"portal/form_page.html",{"form":form,"title":"Edit job","subtitle":"Changes require admin review."})

@login_required
@require_POST
def application_status(request,pk):
    app=get_object_or_404(Application,pk=pk,job__employer=request.user)
    allowed=dict(Application.STATUS_CHOICES)
    status=request.POST.get("status")
    if status not in allowed: return HttpResponseForbidden("Invalid status.")
    app.status=status; app.save(update_fields=["status"])
    messages.success(request,"Application status updated.")
    return redirect("dashboard")
