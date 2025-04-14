from django.urls import path
from  .views import Register, Login, Logout, Dashboard, ClientMessages


from . import views

urlpatterns = [
    path('login/', Login, name='login'),
    path('register/', Register, name='register'),
    path('logout/', Logout, name='logout'),
    path('dashboard/', Dashboard, name='dashboard'),
    path('clientmessages/', ClientMessages, name='clientmessages'),

    path('create_message/', views.CreateMessage, name='create_message'),
    path('messages/', views.MessageList, name='message_list'),
    path('messages/<int:message_id>/', views.ReadMessage, name='read_message'),
]
