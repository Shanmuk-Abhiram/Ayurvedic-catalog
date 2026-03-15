from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),

    # Medicines
    path('medicines/', views.medicines_list, name='medicines'),
    path('medicines/<int:id>/', views.medicine_detail, name='medicine_detail'),

    # Herbs
    path('herbs/', views.herb_list, name='herb_list'),
    path('herbs/<int:id>/', views.herb_detail, name='herb_detail'),
   path('ayurvedic-knowledge/', views.ayurvedic_knowledge, name='ayurvedic_knowledge'),
path('ayurvedic-knowledge/<int:page>/', views.ayurvedic_knowledge_page, name='ayurvedic_knowledge_page'),
path('research/', views.research, name='research'),
path('research/<int:page>/', views.research, name='research_page'),
]
