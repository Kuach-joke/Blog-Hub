from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q, Count
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import Post, Comment, Profile, Category
from .forms import CommentForm, CustomUserCreationForm, ProfileForm

class PostListView(ListView):
    model = Post
    template_name = 'bloghub/post_list.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        queryset = super().get_queryset().filter(status='published')
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(content__icontains=query) |
                Q(tags__icontains=query)
            ).distinct()
        return queryset.order_by('-published_date')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Featured post
        context['featured'] = Post.objects.filter(status='published').order_by('-published_date').first()
        # Categories
        context['categories'] = Category.objects.all()
        # All tags
        context['all_tags'] = set(tag.strip() for post in Post.objects.exclude(tags="") for tag in post.tags.split(","))
        # Recent posts
        context['recent_posts'] = Post.objects.filter(status='published').order_by('-published_date')[:5]
        # Trending authors (last 30 days)
        recent_period = timezone.now() - timedelta(days=30)
        trending = (Post.objects
                        .filter(status='published', published_date__gte=recent_period)
                        .values('author__username')
                        .annotate(post_count=Count('id'))
                        .order_by('-post_count')[:5])
        context['trending_authors'] = trending
        return context

# Detail view for individual post with comments
class PostDetailView(DetailView):
    model = Post
    template_name = 'bloghub/post_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()  # Get the Post
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object
            comment.save()
            return redirect('post-detail', pk=self.object.pk)
        context = self.get_context_data(object=self.object)
        context['comment_form'] = form
        return self.render_to_response(context)

class PostCreateView(CreateView):
    model = Post
    fields = ['title', 'slug', 'content', 'author', 'image', 'tags', 'status', 'published_date']
    template_name = 'bloghub/post_form.html'
    success_url = reverse_lazy('post-list')

class PostUpdateView(UpdateView):
    model = Post
    fields = ['title', 'slug', 'content', 'author', 'image', 'tags', 'status', 'published_date']
    template_name = 'bloghub/post_form.html'
    success_url = reverse_lazy('post-list')


class PostDeleteView(DeleteView):
    model = Post
    template_name = 'bloghub/post_confirm_delete.html'
    success_url = reverse_lazy('post-list')

# Creating a User Signup View
def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect(reverse_lazy('post-list')) # Redirect to post list after signup
    else:
        form = CustomUserCreationForm()
    return render(request, 'bloghub/signup.html', {'form': form})

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created! Please log in.")
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'bloghub/signup.html', {'form': form})

# Profile views

@login_required
def profile_view(request):
    profile = get_object_or_404(Profile, user=request.user)
    return render(request, 'bloghub/profile.html', {'profile': profile})

@login_required
def profile_edit(request):
    profile = get_object_or_404(Profile, user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'bloghub/profile_edit.html', {'form': form})

from django.contrib import messages

def profile_edit(request):
    profile = get_object_or_404(Profile, user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'bloghub/profile_edit.html', {'form': form})


# Category-based post listing view   
class CategoryPostListView(ListView):
    model = Post
    template_name = 'bloghub/post_list.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        self.category = Category.objects.get(slug=self.kwargs['slug'])
        return Post.objects.filter(category=self.category, status='published')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category_selected'] = self.category
        context['categories'] = Category.objects.all()
        context['all_tags'] = set(tag.strip() for post in Post.objects.exclude(tags="") for tag in post.tags.split(","))
        return context

class TagPostListView(ListView):
    model = Post
    template_name = 'bloghub/post_list.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        self.tag = self.kwargs['tag']
        return Post.objects.filter(tags__icontains=self.tag, status='published')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tag_selected'] = self.tag
        context['categories'] = Category.objects.all()
        context['all_tags'] = set(tag.strip() for post in Post.objects.exclude(tags="") for tag in post.tags.split(","))
        return context
    
# This is used for rendering the about view
def about(request):
    return render(request, 'bloghub/about.html')

# This is used for rendering the contact view
def contact(request):
    return render(request, 'bloghub/contact.html')






