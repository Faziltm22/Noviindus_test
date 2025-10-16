from django.contrib import admin
from django.urls import path
from flight_routes import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_route, name='add_route'),
    path('find/', views.find_nth_node, name='find_node'),
    path('longest/', views.find_longest, name='longest_route'),
    path('shortest/', views.shortest_route, name='shortest_route'),
    path('delete/<int:route_id>/', views.delete_route, name='delete_route'),
]

