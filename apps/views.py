from django.views.generic import TemplateView, ListView

from apps.models import User


class HomePageView(TemplateView):
    template_name = 'base/index.html'


class AboutListView(ListView):
    queryset = User.objects.all()
    template_name = 'about/about.html'
    context_object_name = 'users'
