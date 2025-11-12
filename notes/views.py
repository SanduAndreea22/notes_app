from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('notes:index')

    context = {}
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('notes:index')
        else:
            context['error'] = "Date de autentificare invalide."

    return render(request, 'notes/login.html', context)

def logout_view(request):
    logout(request)
    return redirect('notes:login')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('notes:index')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('notes:index')
    else:
        form = RegisterForm()

    return render(request, 'notes/register.html', {'form': form})

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.db.models import Q
import markdown2
from .models import Note, Tag
from .forms import NoteForm, TagForm

@login_required
def index(request):
    q = request.GET.get('q', '').strip()
    tag = request.GET.get('tag')
    sort = request.GET.get('sort', '-updated_at')

    # doar notele utilizatorului logat
    notes = Note.objects.filter(user=request.user)
    if q:
        notes = notes.filter(Q(title__icontains=q) | Q(content__icontains=q))
    if tag:
        notes = notes.filter(tags__id=tag)

    allowed_sorts = ['-updated_at', 'updated_at', '-created_at', 'created_at', '-is_pinned']
    if sort in allowed_sorts:
        notes = notes.order_by(sort)

    context = {
        'notes': notes.select_related().prefetch_related('tags'),
        'q': q,
        'sort': sort,
        'tags': Tag.objects.all(),
        'active_tag': int(tag) if tag else None,
        'markdown': markdown2.Markdown(extras=["fenced-code-blocks", "tables", "strike", "task_list"]),
    }
    return render(request, 'notes/index.html', context)

@login_required
def note_create(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user  # se leagă de userul curent
            note.save()
            form.save_m2m()
            return redirect('notes:index')
    else:
        form = NoteForm()
    return render(request, 'notes/form.html', {'form': form, 'mode': 'create'})

@login_required
def note_update(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('notes:index')
    else:
        form = NoteForm(instance=note)
    return render(request, 'notes/form.html', {'form': form, 'mode': 'update', 'note': note})

@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    note.delete()
    return redirect('notes:index')

@login_required
def toggle_pin(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    note.is_pinned = not note.is_pinned
    note.save()
    return redirect('notes:index')

@login_required
def tags_page(request):
    if request.method == 'POST':
        form = TagForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('notes:tags')
    else:
        form = TagForm()
    return render(request, 'notes/tags.html', {'form': form, 'tags': Tag.objects.all()})
