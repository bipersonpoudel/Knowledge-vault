from django.shortcuts import render,redirect
from django.shortcuts import get_object_or_404
from .forms import postform
from .models import Note
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login

# Create your views here.
@login_required
def home(request):
    notes = Note.objects.filter(owner=request.user)

    return render(request, 'notes/home.html', {
        'notes': notes
    })

@login_required
def add_note(request):
    
    if request.method=="POST":
        form = postform(request.POST)
        if form.is_valid():
            note=form.save(commit=False)
            note.owner=request.user
            note.save()
            return redirect('home')
            
        else:
            return render(request,'notes/forms.html',{'form': form})
        return redirect('home')

    else:
        form = postform()
        return render(request,'notes/forms.html',{'form': form})


@login_required
def note_detail(request,pk):
    note= get_object_or_404(Note,pk=pk,owner=request.user)
    return render(request, 'notes/detail.html', {'note': note})



@login_required
def edit_note(request, pk):
    note = get_object_or_404(
        Note,
        pk=pk,
        owner=request.user
    )

    if request.method == "POST":
        form = postform(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = postform(instance=note)

    return render(request, 'notes/edit.html', {'form': form})
def register(request):
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('home')
    else:
        form=UserCreationForm()
        return render(request,'notes/register.html',{'form':form})




# def register(request):
#     if request.method=='POST':
#         form=UserCreationForm(request.POST)
#         if form.is_valid():
#             user=form.save()
#             login(request,user)
#             return redirect('/')


@login_required
def delete_note(request, pk):
    note = get_object_or_404(
        Note,
        pk=pk,
        owner=request.user
    )

    if request.method == 'POST':
        note.delete()
        return redirect('home')

    return render(request, 'notes/confirm_delete.html', {
        'note': note
    })