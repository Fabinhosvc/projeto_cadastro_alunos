from io import BytesIO


from django.db.models import Count
from django.http.multipartparser import MultiPartParser
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods

from app.models import Aluno

def dashboard(request, contexto=None):
    total_alunos = Aluno.objects.count()
    alunos = Aluno.objects.all()
    context = {
        'total_alunos': total_alunos,
        'alunos': alunos
    }

    return render(request, 'dashboard.html', contexto)

def lista_alunos(request):
    alunos = Aluno.objects.order_by('-criado_em')
    contexto = {'alunos': alunos}
    return render(request, 'lista_alunos.html', contexto)

@require_http_methods(['GET', 'POST'])
def novo_aluno(request):
    if request.method == 'GET':
        return render(request, 'aluno_form.html')

    nome = request.POST.get('nome')
    matricula = request.POST.get('matricula')

    if nome and matricula:
        Aluno.objects.create(nome=nome, matricula=matricula)
        return redirect('lista_alunos')

    contexto = {'erro': 'Preencha nome e preço corretamente.'}
    return render(request, 'aluno_form.html', contexto)

@require_http_methods(['GET', 'PUT'])
def atualizar_aluno(request, id):
    try:
        aluno = Aluno.objects.get(id=id)
    except Aluno.DoesNotExist:
        return redirect('lista_alunos')

    if request.method == 'GET':
        contexto = {'aluno': aluno}
        return render(request, 'aluno_form.html', contexto)

    # Monta o parser para interpretar o corpo da requisição PUT
    stream = BytesIO(request.body)
    parser = MultiPartParser(request.META, stream, request.upload_handlers, request.encoding)

    # data é um QueryDict com os campos do formulário
    # files são os arquivos enviados (se houver)
    data, files = parser.parse()

    nome = data.get('nome', '').strip()
    matricula = data.get('matricula', '').replace(',', '.').strip()

    if nome and matricula:
        try:
            aluno.nome = nome
            aluno.matricula = matricula
            aluno.save()
            return redirect('lista_alunos')
        except Aluno.DoesNotExist:
            contexto = {
                'aluno': aluno,
                'erro': 'Ocorreu um erro ao salvar. Tente novamente.'
            }
            return render(request, 'aluno_form.html', contexto)

    contexto = {
        'aluno': aluno,
        'erro': 'Preencha nome e preço corretamente.'
    }
    return render(request, 'aluno_form.html', contexto)

@require_http_methods(['DELETE'])
def deletar_aluno(request, id):
    aluno = get_object_or_404(Aluno, id=id)
    aluno.delete()
    contexto = { 'mensagem': 'Excluído com sucesso.' }
    return render(request, 'lista_alunos.html', contexto)