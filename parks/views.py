from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .forms import NationalParkForm, NationalParkEditForm
from .models import NationalPark


class ParkListView(ListView):
    model = NationalPark
    template_name = 'parks/park_list.html'
    context_object_name = 'parks'

    def get_queryset(self):
        qs = super().get_queryset()
        search = self.request.GET.get('q', '').strip()
        if search:
            qs = qs.filter(name__icontains=search)
        return qs


class ParkDetailView(DetailView):
    model = NationalPark
    template_name = 'parks/park_detail.html'
    context_object_name = 'park'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['trails'] = self.object.trails.all()
        return ctx


class ParkCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = NationalPark
    form_class = NationalParkForm
    template_name = 'parks/park_form.html'
    permission_required = 'parks.add_nationalpark'

    def get_success_url(self):
        return reverse_lazy('park-detail', kwargs={'pk': self.object.pk})


class ParkUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = NationalPark
    form_class = NationalParkEditForm
    template_name = 'parks/park_form.html'
    permission_required = 'parks.change_nationalpark'

    def get_success_url(self):
        return reverse_lazy('park-detail', kwargs={'pk': self.object.pk})


class ParkDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = NationalPark
    template_name = 'parks/park_confirm_delete.html'
    permission_required = 'parks.delete_nationalpark'
    success_url = reverse_lazy('park-list')