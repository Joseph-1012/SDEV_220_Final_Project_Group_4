from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .forms import ProfileMaker, ProfileTagFilter
from .models import Profile

def post_list(request):
    profiles = Profile.objects.all()
    return render(request, 'blog/post_list.html', {'profiles': profiles})


def post_detail(request, pk):
    profiles = get_object_or_404(Profile, pk=pk)
    return render(request, 'blog/post_detail.html', {'profiles': profiles})


def post_new(request):
    if request.method == "POST":
        form = ProfileMaker(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.userName = request.user
            post.published_date = timezone.now()
            post.save()
            form.save_m2m()
            return redirect('post_detail', pk=post.pk)
    else:
        form = ProfileMaker()
    return render(request, 'blog/post_edit.html', {'form': form})


def filter(request):
    form = ProfileTagFilter()
    return render(request, 'blog/filter.html', {'checks': form})


def filtered_list(request):
    form = ProfileTagFilter(request.GET)
    if form.is_valid():
        data = form.cleaned_data['tags']

        profiles = Profile.objects.all()
        for dat in data :
            profiles = profiles.filter(tags=dat)
        return render(request, 'blog/filtered_list.html', {'filtered': profiles}) 
    else:
        profiles = Profile.objects.all()
    return render(request, 'blog/filtered_list.html', {'filtered': profiles})   