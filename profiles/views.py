from django.shortcuts import render, redirect, get_object_or_404
from .models import Profile, Post
from .forms import ProfileForm, PostForm

def profile_view(request):
    profile, _ = Profile.objects.get_or_create(pk=1)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.profile = profile
            post.save()
            return redirect('profile')
    else:
        form = PostForm()

    posts = profile.posts.all()
    return render(request, 'profiles/profile.html', {
        'profile': profile,
        'form': form,
        'posts': posts,
    })

def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(pk=1)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'profiles/edit_profile.html', {'form': form})

def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
    return redirect('profile')