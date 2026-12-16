from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.views.generic import TemplateView

from parks.models import NationalPark
from .forms import TrailCreateForm, TrailEditForm
from .models import Trail


class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['latest_trails'] = Trail.objects.select_related('park')[:6]
        context['featured_parks'] = NationalPark.objects.all()[:4]
        context['total_trails'] = Trail.objects.count()
        context['total_parks'] = NationalPark.objects.count()
        return context


class SavedTrailsView(LoginRequiredMixin, TemplateView):
    template_name = 'trails/trail_saved.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['saved_trails'] = self.request.user.saved_trails.select_related('park', 'created_by')
        return context


class TrailListView(ListView):
    model = Trail
    template_name = 'trails/trail_list.html'
    context_object_name = 'trails'

    def get_queryset(self):
        qs = super().get_queryset().select_related('park', 'created_by')
        search_query = self.request.GET.get('q', '').strip()
        difficulty = self.request.GET.get('difficulty', '').strip()
        park_id = self.request.GET.get('park', '').strip()

        if search_query:
            qs = qs.filter(name__icontains=search_query)
        if difficulty:
            qs = qs.filter(difficulty=difficulty)
        if park_id:
            qs = qs.filter(park_id=park_id)

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['parks'] = NationalPark.objects.all()
        ctx['selected_difficulty'] = self.request.GET.get('difficulty', '')
        ctx['selected_park'] = self.request.GET.get('park', '')
        return ctx


class TrailDetailView(DetailView):
    model = Trail
    template_name = 'trails/trail_detail.html'
    context_object_name = 'trail'


class TrailCreateView(LoginRequiredMixin, CreateView):
    model = Trail
    form_class = TrailCreateForm
    template_name = 'trails/trail_form.html'

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('trail-detail', kwargs={'pk': self.object.pk})


class TrailOwnerMixin(UserPassesTestMixin):
    def test_func(self):
        trail = self.get_object()
        return trail.created_by == self.request.user or self.request.user.is_superuser


class TrailUpdateView(LoginRequiredMixin, TrailOwnerMixin, UpdateView):
    model = Trail
    form_class = TrailEditForm
    template_name = 'trails/trail_form.html'

    def get_success_url(self):
        return reverse_lazy('trail-detail', kwargs={'pk': self.object.pk})


class TrailDeleteView(LoginRequiredMixin, TrailOwnerMixin, DeleteView):
    model = Trail
    template_name = 'trails/trail_confirm_delete.html'
    success_url = reverse_lazy('trail-list')


class ToggleSaveTrailView(LoginRequiredMixin, View):
    def post(self, request, pk):
        trail = get_object_or_404(Trail, pk=pk)
        if request.user in trail.saved_by.all():
            trail.saved_by.remove(request.user)
        else:
            trail.saved_by.add(request.user)
        return redirect('trail-detail', pk=trail.pk)
