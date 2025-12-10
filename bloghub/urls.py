from django.urls import path
from .views import (
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    signup,
    profile_view,
    profile_edit,
    TagPostListView,
    CategoryPostListView,
    about,
    contact,
)

urlpatterns = [
    path('', PostListView.as_view(), name='post-list'), # Homepage
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('post/new/', PostCreateView.as_view(), name='post-create'),
    path('post/<int:pk>/edit/', PostUpdateView.as_view(), name='post-update'),
    path('post/<int:pk>/delete/', PostDeleteView.as_view(), name='post-delete'),
    path('signup/', signup, name='signup'),
    path('profile/', profile_view, name='profile'),
    path('profile/edit/', profile_edit, name='profile_edit'),
    path('tag/<str:tag>/', TagPostListView.as_view(), name='tag-posts'),
    path('category/<slug:slug>/', CategoryPostListView.as_view(), name='category-posts'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
]


