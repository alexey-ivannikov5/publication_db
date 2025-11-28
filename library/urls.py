from django.urls import path
from . import views

app_name = 'library'

urlpatterns = [
    path("index/", views.index, name="index"),
    path('', views.PublicationListView.as_view(), name='publication_list'),
    path('create/', views.PublicationCreateView.as_view(),
         name='publication_create'),
    path('article/<slug:slug>/', views.PublicationDetailView.as_view(),
         name='publication_detail'),
    path('article/<slug:slug>/edit/',
         views.PublicationUpdateView.as_view(), name='publication_update'),
    path('article/<slug:slug>/delete/',
         views.PublicationDeleteView.as_view(), name='publication_delete')
]
