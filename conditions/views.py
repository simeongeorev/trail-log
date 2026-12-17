from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView

from trails.models import Trail
from .forms import ConditionReportForm, TrailReviewForm
from .models import ConditionReport, TrailReview
from .tasks import resize_condition_photo


class AuthorOwnerMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        return obj.author == self.request.user or self.request.user.is_superuser


class TrailCreateMixin:
    def get_trail(self):
        return get_object_or_404(Trail, pk=self.kwargs['trail_pk'])

    def form_valid(self, form):
        form.instance.trail = self.get_trail()
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['trail'] = self.get_trail()
        return context


class TrailDetailRedirectMixin:
    def get_success_url(self):
        return reverse_lazy('trail-detail', kwargs={'pk': self.object.trail.pk})


class TrailContextMixin:
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['trail'] = self.get_object().trail
        return context


class ConditionReportCreateView(
    LoginRequiredMixin, TrailCreateMixin, TrailDetailRedirectMixin, CreateView
):
    model = ConditionReport
    form_class = ConditionReportForm
    template_name = 'conditions/condition_form.html'

    def form_valid(self, form):
        trail = get_object_or_404(Trail, pk=self.kwargs['trail_pk'])
        form.instance.trail = trail
        form.instance.author = self.request.user
        response = super().form_valid(form)
        if self.object.photo:
            resize_condition_photo.delay(self.object.pk)
        return response


class ConditionReportUpdateView(
    LoginRequiredMixin, AuthorOwnerMixin, TrailContextMixin, TrailDetailRedirectMixin, UpdateView
):
    model = ConditionReport
    form_class = ConditionReportForm
    template_name = 'conditions/condition_form.html'


class ConditionReportDeleteView(LoginRequiredMixin, AuthorOwnerMixin, TrailDetailRedirectMixin, DeleteView):
    model = ConditionReport
    template_name = 'conditions/condition_confirm_delete.html'


class TrailReviewCreateView(
    LoginRequiredMixin, TrailCreateMixin, TrailDetailRedirectMixin, CreateView
):
    model = TrailReview
    form_class = TrailReviewForm
    template_name = 'conditions/review_form.html'


class TrailReviewUpdateView(
    LoginRequiredMixin, AuthorOwnerMixin, TrailContextMixin, TrailDetailRedirectMixin, UpdateView
):
    model = TrailReview
    form_class = TrailReviewForm
    template_name = 'conditions/review_form.html'


class TrailReviewDeleteView(LoginRequiredMixin, AuthorOwnerMixin, TrailDetailRedirectMixin, DeleteView):
    model = TrailReview
    template_name = 'conditions/review_confirm_delete.html'
