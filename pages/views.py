from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Note


@login_required
def addPageView(request):
    if request.method == 'POST':
        item = request.POST.get('content', '').strip()

        if len(item) > 0:
            Note.objects.create(
                owner=request.user,
                content=item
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

    return render(request, 'pages/index.html', {'items': items})