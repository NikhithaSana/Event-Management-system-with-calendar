from django.shortcuts import render, redirect
from .models import Event
from .forms import EventForm




def add_event(request):
    if request.method == "POST":
        title=request.POST['title']
        description=request.POST['description']
        calendar=request.POST['calendar']

        Event.objects.create(
            title=title,
            description=description,
            calendar=calendar
        )
        return redirect('event_list')
    return render(request,'events/event_form.html')

def event_list(request):
    events=Event.objects.all()
    return render(request,'events/event_list.html',{'events':events})

def update_event(request, id):
    events=Event.objects.get(id=id)
    if request.method=="POST":
        title=request.POST['title']
        description=request.POST['description']
        calendar=request.POST['calendar']
        events.save()
        return redirect('event_list')
    return render(request, 'events/event_form.html',{'event':events})

def delete_event(request, id):
    events=Event.objects.get(id=id)
    events.delete()
    return redirect('event_list')

def event_form(request):
    form=EventForm()
    if request.method=="POST":
        form = EventForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
    return render(request,'events/form.html',{'form':form})
