from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Note


@login_required
def addPageView(request):
    if request.method == 'POST':
        item = request.POST.get('content', '').strip()
        public = request.POST.get('public') == 'on'

        if len(item) > 0:
            Note.objects.create(
                owner=request.user,
                content=item,
                public=public
            )

    return redirect('/')


@login_required
def erasePageView(request):
    if request.method == 'POST':
        Note.objects.filter(owner=request.user).delete()

    return redirect('/')


@login_required
def homePageView(request):
    items = Note.objects.filter(owner=request.user)
    public_items = Note.objects.filter(public=True)

    return render(request, 'pages/index.html', {
        'items': items,
        'public_items': public_items
    })


@login_required
def notePageView(request):
    note_id = request.GET.get('id')

    #FLAW 1: Broken Access Control
    note = get_object_or_404(Note, pk=note_id)

    #FIX: Verify that the note belongs to the authenticated user.
    #note = get_object_or_404(Note, pk=note_id, owner=request.user)

    return HttpResponse(
    f"Logged in as: {request.user.username}\n"
    f"Note owner: {note.owner.username}\n"
    f"Note ID: {note.id}\n"
    f"Content: {note.content}",
    content_type='text/plain'
)
