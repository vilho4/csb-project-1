from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LogoutView
from pages.auth import NotebookLoginView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', NotebookLoginView.as_view(
        template_name='pages/login.html'
    ), name='login'),
    path('logout/', LogoutView.as_view(next_page='/')),
    path('', include('pages.urls'))
]
