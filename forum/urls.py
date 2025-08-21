from django.urls import path
from . import views
from . import auth_views

urlpatterns = [
    # Authentication
    path('auth/login/', auth_views.login_view, name='login'),
    path('auth/register/', auth_views.register_view, name='register'),
    path('auth/logout/', auth_views.logout_view, name='logout'),
    path('auth/user/', auth_views.current_user_view, name='current-user'),
    
    # Categories
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    
    # Discussions
    path('discussions/', views.DiscussionListView.as_view(), name='discussion-list'),
    path('discussions/<int:pk>/', views.DiscussionDetailView.as_view(), name='discussion-detail'),
    path('discussions/recent/', views.recent_discussions_view, name='recent-discussions'),
    
    # Replies
    path('discussions/<int:discussion_id>/replies/', views.ReplyListCreateView.as_view(), name='reply-list-create'),
    path('replies/<int:pk>/', views.ReplyDetailView.as_view(), name='reply-detail'),
    
    # User profiles
    path('users/<int:user_id>/profile/', views.user_profile_view, name='user-profile'),
]
