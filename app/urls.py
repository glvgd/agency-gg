from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    # Главная страница
    path('', views.index, name='index'),
    path('about_us/', views.about_us, name='about_us'),
    path('post_detail/<int:id>', views.post_detail, name='post_detail'),
    path('contacts/', views.contacts_page, name='contacts'),
    
    # Каталог недвижимости
    path('properties/', views.property_list, name='property_list'),
    path('property/<int:property_id>/', views.property_detail, name='property_detail'),
    path('property/add/', views.add_property, name='add_property'),
    path('property/<int:property_id>/add_inspection/', views.add_inspection, name='add_inspection'),
    
    # Собственники
    path('owners/', views.owner_list, name='owner_list'),
    path('owner/<int:owner_id>/', views.owner_detail, name='owner_detail'),
    
    # Договоры
    path('contracts/', views.contracts_list, name='contracts_list'),
    path('contract/add/', views.add_contract, name='add_contract'),
    
    # Отчеты
    path('reports/', views.reports, name='reports'),
    
    #Действия пользователя
    path('logout/', views.logout_view, name='logout'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile, name='profile'),
    path('profile_edit/', views.edit_profile, name='edit_profile'),
    
    #Действия администратора
    path('message_del/<int:id>', views.delete_message, name='message_del'),
    path('post_delete/<int:id>', views.post_del, name='post_del'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)