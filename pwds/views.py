from django.shortcuts import render,redirect
from .models import Pwd
from .forms import PwdForms
from django.db.models import Q
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4,landscape
from django.conf import settings
import os


def pwdhome(request):
    return render(request,'pwd/pwdhome.html')


def pwdnew(request):
    if request.method=='POST':
        data=request.POST
        photo=request.FILES.get('photo')
        signature=request.FILES.get('signature')
        front=request.FILES.get('front')
        back=request.FILES.get('back')
        try:
            Pwd.objects.create(idnumber=data['idnumber'],
                                    fullname=data['fullname'],
                                    disability=data['disability'],
                                    address=data['address'],
                                    dateofbirth=data['dateofbirth'],
                                    sex=data['sex'],
                                    dateissue=data['dateissue'],
                                    bloodtype=data['bloodtype'],
                                    guardian=data['guardian'],
                                    contact=data['contact'],
                                    signature=signature,
                                    photo=photo,front=front,back=back)
            res=Pwd.objects.all()
            context={'data':res}
            return render(request,'pwd/pwdlist.html',context)
        except Exception as e:
            return HttpResponse(str(e))
    else:
        form=PwdForms
        return render(request,'pwd/pwdentry.html',{'form':form})
    
def pwdlist(request):
        rw=Pwd.objects.all()
        if request.method=='POST':
            cri=request.POST['txtsearch']
            rw=Pwd.objects.filter(Q(fullname__icontains=cri)|Q(address__icontains=cri)|Q(idnumber__icontains=cri)).all().order_by('fullname')
        return render(request,'pwd/pwdlist.html',{'data':rw})

def viewPwda4(request,pk):
    data=Pwd.objects.filter(idnumber=pk)
    def centerstring(text,tv,p,alyn):
        tw=p.stringWidth(text)
        pw=p._pagesize[0]
        al=pw-(alyn)
        return p.drawString((al-tw)/2,tv,text)
    pagesize=[8.27*inch,2.5*inch]
    response=HttpResponse(content_type='application/pdf')
    response['Content-Disposition']='inline;filename='+f"{pk}"
    p=canvas.Canvas(response,pagesize=A4)
    bg=os.path.join(settings.STATIC_ROOT,'pwd/FRONT.jpg')
    p.drawImage(bg,30,670,3.37*inch,2.14*inch)
    p.setFontSize(10)
    for i in data:
        p.setTitle(i.idnumber)
        p.setFillColor(colors.red)
        p.setFont('Helvetica-Bold',7)
        centerstring(i.idnumber,687,p,135)
        p.setFillColor(colors.black)
        p.setFontSize(9)
        p.setFont('Helvetica-Bold',8)
        centerstring(i.fullname,758,p,360)
        centerstring(i.disability,730,p,360)
        p.setFont('Helvetica-Bold',6)
        bg=os.path.join(settings.STATIC_ROOT,'pwd/BACK.jpg')
        p.drawImage(bg,320,670,3.37*inch,2.13*inch)
        centerstring(i.address,803,p,-340)
        p.setFontSize(7)
        centerstring(str(i.dateofbirth.strftime('%B %d, %Y')),791,p,-240)
        centerstring(i.sex,791,p,-460)
        centerstring(str(i.dateissue.strftime('%B %d, %Y')),779,p,-240)
        centerstring(i.bloodtype,779,p,-460)
        centerstring(i.guardian,755,p,-360)
        centerstring(i.contact,743,p,-360)
        try:
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.photo)),203,700.62,56.1,71)
        except:
            pass
        try:
            p.setFillAlpha(0.8)
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.signature)),80,700,70,18)
        except:
            pass
        p.setFillAlpha(1)
        p.setFontSize(6)
    p.showPage()
    p.save()
    return response


def unified(request,pk):
    data=Pwd.objects.filter(id=pk)
    def centerstring(text,tv,p,alyn):
        tw=p.stringWidth(text)
        pw=p._pagesize[0]
        al=pw-(alyn)
        return p.drawString((al-tw)/2,tv,text)
    pagesize=[2.5*inch,8.27*inch]
    response=HttpResponse(content_type='application/pdf')
    response['Content-Disposition']='inline;filename='+f"{pk}"
    p=canvas.Canvas(response,pagesize=pagesize)

    p.setFontSize(10)
    for i in data:
        try:
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.front)),10,320,2.14*inch,3.38*inch)
        except:
            pass
        try:
            p.setFillAlpha(0.8)
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.back)),10,40,2.14*inch,3.38*inch)
        except:
            pass
        p.setFillAlpha(1)
        p.setFontSize(6)
    p.showPage()
    p.save()
    return response

def pwddelete(request,pk):
    try:
        data=Pwd.objects.get(idnumber=pk)
        data.delete()
        return redirect('pwdlist')
    except Exception as e:
        return HttpResponse(str(e))
    
def pwdupdate(request,pk):
    pwd=Pwd.objects.get(idnumber=pk)
    if request.method=="POST":
        form=PwdForms(request.POST,request.FILES,instance=pwd)
        if form.is_valid():
            form.save()
            return redirect('pwdlist')
    else:
        form=PwdForms(instance=pwd)
    return render(request,'pwd/pwdupdate.html',{'form':form})



