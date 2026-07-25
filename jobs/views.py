from django.shortcuts import render
from .models import JobApplication
from .forms import JobApplicationForm
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.contrib import messages

# Create your views here.
def home(request):
    total = JobApplication.objects.count()
    applied = JobApplication.objects.filter(status="Applied").count()
    interview = JobApplication.objects.filter(status="Interview").count()
    offer = JobApplication.objects.filter(status="Offer").count()
    accepted = JobApplication.objects.filter(status="Accepted").count()
    rejected = JobApplication.objects.filter(status="Rejected").count()

    context = {
        "total": total,
        "applied": applied,
        "interview": interview,
        "offer": offer,
        "accepted": accepted,
        "rejected": rejected,
    }

    return render(request, "home.html", context)

def job_list(request):
    jobs = JobApplication.objects.all()

    context = {
        "jobs": jobs
    }

    return render(request, "jobs/list.html", context)

def job_create(request):

    if request.method == "POST":

        form = JobApplicationForm(request.POST)

        if form.is_valid():

            form.save()
            messages.success(request, "Job Application Added Successfully!")

            return redirect("job_list")

    else:

        form = JobApplicationForm()

    return render(request,"jobs/create.html",{"form": form})


def job_update(request, id):

    job = get_object_or_404(JobApplication, id=id)

    if request.method == "POST":

        form = JobApplicationForm(request.POST, instance=job)

        if form.is_valid():

            form.save()
            messages.success(request, "Application Updated Successfully!")

            return redirect("job_list")

    else:

        form = JobApplicationForm(instance=job)

    return render(request,"jobs/update.html",{"form": form})


def job_delete(request, id):

    job = get_object_or_404(JobApplication, id=id)

    if request.method == "POST":

        messages.success(request, "Application Deleted Successfully!")
        job.delete()

        return redirect("job_list")

    return render(request,"jobs/delete.html",{"job": job})


def job_detail(request, id):

    job = get_object_or_404(JobApplication, id=id)

    return render(request,"jobs/detail.html",{"job": job})