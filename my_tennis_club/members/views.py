from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Member
from django.db.models import Q

def members(request):
    mymembers = Member.objects.all().values()
    context = {
        'mymembers': mymembers,
    }

    template = loader.get_template('allmembers.html')
    return HttpResponse(template.render(context,request))

def details(request, id):
  mymember = Member.objects.get(id=id)
  template = loader.get_template('details.html')
  context = {
    'mymember': mymember,
  }
  return HttpResponse(template.render(context, request))
def main(request):
   template = loader.get_template('main.html')
   return HttpResponse(template.render())
def error_temp(request,):
   return render(request, '404.html', status=404)
def test(request):
   template = loader.get_template("master.html")
   context = {
    'fruits': ['Apple', 'Banana', 'Cherry'],   
    }
   return HttpResponse(template.render(context,request))