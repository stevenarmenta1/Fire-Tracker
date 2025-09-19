from django.shortcuts import render

def index(request):
    '''The home page for Fire Tracker.'''
    return render(request, 'fire_tracker/index.html')
