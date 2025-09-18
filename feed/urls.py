from django.urls import path
from .views import HomePageView,PostDetailView,AddPostView, AboutView

app_name = 'feed'

urlpatterns = [
    path('', HomePageView.as_view(), name='index'),
    path('details/<int:pk>/', PostDetailView.as_view(), name='detail'),
    path('post/', AddPostView.as_view(), name='post'),
    path('about/', AboutView.as_view(), name='about'),
]