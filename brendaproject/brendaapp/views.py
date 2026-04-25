from django.shortcuts import render
import datetime

# Create your views here.

def brenda(request):
    now = datetime.datetime.now()
    greeting =''
    if now.hour < 12:
        greeting = "goodmorning"
    if now.hour>=12:
        greeting = "good afternoon"
    else:
        greeting ='good evening'
    context = {
       "name": "brenda",
       "greeting" : greeting,
       "time":"now.hour",
       "date": datetime.datetime.now()
     }
    
    return render(request,'brenda.html',context)
