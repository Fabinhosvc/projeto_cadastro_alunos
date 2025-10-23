from django.contrib import admin
from django.urls import path, include
from app.views import dashboard

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('admin/', admin.site.urls),
    path('alunos/', include('app.urls')), # inclui as rotas do app

]

