import base64
import json
from django.shortcuts import render,redirect,get_object_or_404
from django.core.files.base import ContentFile
from django.http import JsonResponse,HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from .models import Senior
from django.conf import settings
import os
from datetime import datetime
from django.db.models import Q
from django.core.paginator import Paginator
from .forms import SeniorForm

def home(request):
    return render(request,'base.html')

def senior(request):
    return render(request,'senior/seniorhome.html')

def seniorlist(request):
    data=Senior.objects.all()
    paginator = Paginator(data, 10)  # Show 25 contacts per page.
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request,'senior/seniorlist.html',{'data':data,"page_obj": page_obj})

def seniordelete(request,pk):
    try:
        data=Senior.objects.get(idnumber=pk)
        data.delete()
        return redirect('seniorlist')
    except Exception as e:
        return HttpResponse(str(e))
    
def seniorupdate(request,pk):
    senior=Senior.objects.get(idnumber=pk)
    if request.method=="POST":
        form=SeniorForm(request.POST,request.FILES,instance=senior)
        if form.is_valid():
            form.save()
            return redirect('seniorlist')
    else:
        form=SeniorForm(instance=senior)
    return render(request,'senior/seniorupdate.html',{'form':form})
def seniorfylter(request):
    data=Senior.objects.all()
    paginator = Paginator(data, 10)  # Show 25 contacts per page.
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    if request.method=='POST':
        cri=request.POST.get('search')
        data=Senior.objects.filter(Q(idnumber__icontains=cri)|Q(fullname__icontains=cri))
        return render(request,'senior/fylter.html',{'data':data,"page_obj": page_obj})
    else:
        return render(request,'senior/seniorlist.html',{'data':data,"page_obj": page_obj})

def seniorcamera(request,pk):
    data=Senior.objects.get(idnumber=pk)
    return render(request,'senior/seniorid.html',{'data':data})



def newsenior(request):
    if request.method =="POST":
        data=request.POST
        photo=request.FILES.get('photo')
        signature=request.FILES.get('signature')
        try:
            Senior.objects.create(idnumber=data['idnumber'],fullname=data['fullname']
                                ,address=data['address'],birthplace=data['birthplace'],
                                dateofbirth=data['birthday'],sex=data['sex'],dateissue=data['dateissue'],photo=photo,signature=signature)

            res=Senior.objects.filter(idnumber=data['idnumber']).all()
            context={'data':res}
            return render(request,'senior/seniorlist.html',context)
        except Exception as e:
            return HttpResponse(f'Error : {e}')
    else:
        return render(request,'senior/seniorentry.html')
    
def viewseniorid(request,pk):
    data=Senior.objects.filter(idnumber=pk)
    def centerstring(text,tv,p,alyn):
        tw=p.stringWidth(text)
        pw=p._pagesize[0]
        al=pw-(alyn)
        return p.drawString((al-tw)/2,tv,text)
    pagesize=[3.37*inch,2.14*inch]
    response=HttpResponse(content_type='application/pdf')
    response['Content-Disposition']='inline;filename='+f"{pk}"
    p=canvas.Canvas(response,pagesize=pagesize)
    bg=os.path.join(settings.STATIC_ROOT,'FRONT.jpg')
    p.drawImage(bg,0,0,3.37*inch,2.14*inch)
    p.setFontSize(10)
    for i in data:
        p.setTitle(i.idnumber)
        p.setFillColor(colors.red)
        centerstring(i.idnumber,132,p,-180)
        p.setFillColor(colors.black)
        p.setFontSize(9)
        p.setFont('Helvetica-Bold',8)
        centerstring(i.fullname,93,p,50)
        p.setFont('Helvetica-Bold',6)
        centerstring(i.address,73,p,50)
        centerstring(i.birthplace,54,p,50)  
        p.setFontSize(6)
        centerstring(str(i.dateofbirth.strftime('%m/%d/%Y')),37,p,179)
        centerstring(i.sex,37,p,45)
        centerstring(str(i.dateissue.strftime('%m/%d/%Y')),37,p,-125)
        
        try:
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.photo)),185.56,49.62,54,60)
        except:
            pass
        try:
            p.setFillAlpha(0.8)
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.signature)),33,11,70,19)
        except:
            pass
        p.setFillAlpha(1)
        p.setFontSize(6)
        centerstring(i.fullname,11,p,100)
    p.showPage()
    bg=os.path.join(settings.STATIC_ROOT,'BACK.jpg')
    p.drawImage(bg,0,0,3.37*inch,2.13*inch)
    p.showPage()
    p.save()
    return response

def viewseniora4(request,pk):
    data=Senior.objects.filter(idnumber=pk)
    def centerstring(text,tv,p,alyn):
        tw=p.stringWidth(text)
        pw=p._pagesize[0]
        al=pw-(alyn)
        return p.drawString((al-tw)/2,tv,text)
    pagesize=[8.27*inch,2.5*inch]
    response=HttpResponse(content_type='application/pdf')
    response['Content-Disposition']='inline;filename='+f"{pk}"
    p=canvas.Canvas(response,pagesize=A4)
    bg=os.path.join(settings.STATIC_ROOT,'FRONT.jpg')
    p.drawImage(bg,30,670,3.37*inch,2.14*inch)
    p.setFontSize(10)
    for i in data:
        p.setTitle(i.idnumber)
        p.setFillColor(colors.red)
        centerstring(i.idnumber,802,p,110)
        p.setFillColor(colors.black)
        p.setFontSize(9)
        p.setFont('Helvetica-Bold',8)
        centerstring(i.fullname,763,p,330)
        p.setFont('Helvetica-Bold',6)
        try:
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.photo)),215.5,720.62,54,59)
        except:
            pass
        centerstring(i.address,743,p,330)
        centerstring(i.birthplace,724,p,330) 
        p.setFontSize(6)
        centerstring(str(i.dateofbirth.strftime('%m/%d/%Y')),707,p,470)
        centerstring(i.sex,707,p,334)
        centerstring(str(i.dateissue.strftime('%m/%d/%Y')),707,p,170)

        try:
            p.setFillAlpha(0.8)
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.signature)),60,682,70,18)
        except:
            pass
        p.setFillAlpha(1)
        p.setFontSize(6)
   
        centerstring(i.fullname,681,p,405)

    bg=os.path.join(settings.STATIC_ROOT,'BACK.jpg')
    p.drawImage(bg,320,670,3.37*inch,2.13*inch)
    p.showPage()
    p.save()
    return response

def save_image(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        image_data = data.get('image')
        idnumber=data.get('idnum')
        
        # Decode the base64 string
        format, imgstr = image_data.split(';base64,') 
        ext = format.split('/')[-1] 
        file_name = f"{idnumber}.{ext}"
        
        image_file = ContentFile(base64.b64decode(imgstr), name=file_name)
      
        # Save to SQLite
        Senior.objects.filter(idnumber=idnumber).update(photo=f'senior/photo/{file_name}')
        
        return JsonResponse({'status': 'success', 'id': idnumber})
    return JsonResponse({'status': 'failed'}, status=400)