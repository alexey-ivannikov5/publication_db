from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Publication
from .forms import PublicationForm

class PublicationListView(ListView):
    model = Publication
    template_name = 'library/publication_list.html'
    context_object_name = 'publications'
    paginate_by = 10

    def get_queryset(self):
        queryset = Publication.objects.filter(status='pub')
        
        search_query = self.request.GET.get('q')
        
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |               
                Q(short_description__icontains=search_query) |   
                Q(content__icontains=search_query) |            
                Q(author__username__icontains=search_query) |    
                Q(author__first_name__icontains=search_query) | 
                Q(author__last_name__icontains=search_query) |   
                Q(tags__name__icontains=search_query)    
            ).select_related( 
                'author', 'category'
            ).distinct()

        return queryset.order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        return context

class PublicationDetailView(DetailView):
    model = Publication
    template_name = 'library/publication_detail.html'
    context_object_name = 'publication'

class PublicationCreateView(LoginRequiredMixin, CreateView):
    model = Publication
    form_class = PublicationForm
    template_name = 'library/publication_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class PublicationUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Publication
    form_class = PublicationForm
    template_name = 'library/publication_form.html'

    def test_func(self):
        publication = self.get_object()
        return self.request.user == publication.author

class PublicationDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Publication
    template_name = 'library/publication_confirm_delete.html'
    success_url = reverse_lazy('library:publication_list')

    def test_func(self):
        publication = self.get_object()
        return self.request.user == publication.author
