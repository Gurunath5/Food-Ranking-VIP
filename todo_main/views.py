from django.http import HttpResponse
from django.shortcuts import render
from rank.models import Rank

def home(request):
    ranks=Rank.objects.all().order_by('-amount')
    first_rank=ranks.first() if ranks.exists() else None
    remains=ranks[1:]
    return render(request,'home.html',{
        'remains':remains,
        'first_rank':first_rank
    })