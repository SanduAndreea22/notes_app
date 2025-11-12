from django.urls import path
from . import views

app_name = 'notes'

urlpatterns = [
    # auth
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),

    # notes
    path('', views.index, name='index'),
    path('create/', views.note_create, name='create'),
    path('note/<int:pk>/', views.note_update, name='update'),
    path('note/<int:pk>/delete/', views.note_delete, name='delete'),
    path('note/<int:pk>/toggle-pin/', views.toggle_pin, name='toggle_pin'),
    path('tags/', views.tags_page, name='tags'),
]
