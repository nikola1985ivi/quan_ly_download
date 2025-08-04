# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.dashboard, name='dashboard'),
#     path('create/', views.create_project, name='create'),
#     path('update/<int:pk>/', views.update_project, name='update'),
#     path('delete/<int:pk>/', views.delete_project, name='delete'),
#     path('toggle/<int:pk>/', views.toggle_url_status, name='toggle'),
#     path('download/<uuid:uuid>/', views.download_file, name='download'),
    
# ]


from django.urls import path
from .views import (
    dashboard, create_project, update_project, delete_project,
    toggle_url_status, download_file, login_view, logout_view
)

urlpatterns = [
    path('dashboard/', dashboard, name='dashboard'),
    path('create/', create_project, name='create_project'),
    path('update/<int:pk>/', update_project, name='update_project'),
    path('delete/<int:pk>/', delete_project, name='delete_project'),
    path('toggle/<int:pk>/', toggle_url_status, name='toggle_url_status'),
    path('download/<uuid:uuid>/', download_file, name='download_file'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]

