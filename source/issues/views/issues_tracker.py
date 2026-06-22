from urllib.parse import urlencode
from django.db.models import Q
from django.urls import reverse
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView
from issues.models import Issue
from issues.forms import IssueForm, SimpleSearchForm


class IssueListView(ListView):
    template_name = "issues/issue_list.html"
    model = Issue
    context_object_name = "issues"
    ordering = ['created_at']
    paginate_by = 4
    paginate_orphans = 1

    def dispatch(self, request, *args, **kwargs):
        self.form = self.get_search_form()
        self.search_value = self.get_search_value()
        return super().dispatch(request, *args, **kwargs)

    def get_search_form(self):
        return SimpleSearchForm(self.request.GET)

    def get_search_value(self):
        if self.form.is_valid():
            return self.form.cleaned_data['search']
        return None

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = self.form

        if self.search_value:
            context['query'] = urlencode({'search': self.search_value})
            context['search_value'] = self.search_value
        return context

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.search_value:
            queryset = queryset.filter(
                Q(summary__icontains=self.search_value) | Q(description__icontains=self.search_value)
            )
        return queryset

class IssueDetailView(DetailView):
    template_name = "issues/issue_detail.html"
    model = Issue
    context_object_name = "issue"


class IssueCreateView(CreateView):
    template_name = "issues/issue_create.html"
    model = Issue
    context_object_name = "issue"
    form_class = IssueForm

    def get_success_url(self):
        return reverse('project_detail', kwargs={'pk': self.object.project.pk})


class IssueUpdateView(UpdateView):
    template_name = "issues/issue_update.html"
    model = Issue
    context_object_name = "issue"
    form_class = IssueForm

    def get_success_url(self):
        return reverse('issue_detail', kwargs={'pk': self.object.pk})

class IssueDeleteView(DeleteView):
    template_name = "issues/issue_confirm_delete.html"
    model = Issue

    def form_valid(self, form):
        self.project_pk = self.object.project.pk
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('project_detail', kwargs={'pk': self.project_pk})

