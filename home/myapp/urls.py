from django.contrib import admin
from django.urls import path
from myapp import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('' , views.index , name='myapp'),
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('product/', views.product, name='products'),
    path('singleblog/<int:id>/', views.singleblog, name='singleblog'),
    path('contact/', views.contact, name='contact'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)