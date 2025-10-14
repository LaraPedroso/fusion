from django.views.generic import TemplateView
from .models import Servico, Equipe, Recurso

class IndexView(TemplateView): 
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super(IndexView, self).get_context_data(**kwargs)
        context['servicos'] = Servico.objects.order_by('?').all()
        context['funcionarios'] = Equipe.objects.order_by('?').all()
        context['recursos'] = Recurso.objects.order_by('?').all()
        return context