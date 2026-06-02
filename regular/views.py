from django.shortcuts import render,redirect
from .models import Regular_Information
from .forms import RegularForms
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.pagesizes import A4
from django.conf import settings
import os
from PIL import Image, ImageDraw
from django.db.models import Q

# Create your views here.
def regular_home(request):
    return render(request,'regular/rhome.html')

def regular_new(request):
    if request.method=='POST':
        data=request.POST
        photo=request.FILES.get('photo')
        signature=request.FILES.get('signature')
        try:
            Regular_Information.objects.create(idno=data['idno'],
                                    lastname=data['lastname'],
                                    firstname=data['firstname'],
                                    middlename=data['middlename'],
                                    extname=data['extname'],
                                    position=data['position'],
                                    office=data['office'],
                                    birthday=data['birthday'],
                                    sex=data['sex'],
                                    birthplace=data['birthplace'],
                                    gsis=data['gsis'],
                                    philhealth=data['philhealth'],
                                    tin=data['tin'],
                                    pagibig=data['pagibig'],
                                    sss=data['sss'],
                                    philsys=data['philsys'],
                                    blood=data['blood'],
                                    contact=data['contact'],
                                    icoe=data['icoe'],
                                    icoe_address=data['icoe_address'],
                                    icoe_contact=data['icoe_contact'],
                                    dateissue=data['dateissue'],
                                    valid=data['valid'],                    
                                    signature=signature,
                                    photo=photo)
            res=Regular_Information.objects.all().order_by('lastname')
            context={'data':res}
            return render(request,'regular/rlist.html',context)
        except Exception as e:
            return HttpResponse(str(e))
    else:
        form=RegularForms
        return render(request,'regular/rentry.html',{'form':form})
    
def regular_list(request):
        rw=Regular_Information.objects.all().order_by('lastname')
        if request.method=='POST':
             cri=request.POST['txtsearch']
             rw=Regular_Information.objects.filter(Q(idno__icontains=cri)|Q(lastname__icontains=cri)\
                                           |Q(firstname__icontains=cri)|Q(middlename__icontains=cri)).order_by('lastname')

        return render(request,'regular/rlist.html',{'data':rw})

def regular_a4(request,pk):
    data=Regular_Information.objects.filter(id=pk)
    def centerstring(text,tv,p,alyn):
        tw=p.stringWidth(text)
        pw=p._pagesize[0]
        al=pw-(alyn)
        return p.drawString((al-tw)/2,tv,text)
    pagesize=[8.27*inch,2.5*inch]
    response=HttpResponse(content_type='application/pdf')
    response['Content-Disposition']='inline;filename='+f"{pk}"
    p=canvas.Canvas(response,pagesize=A4)
    bg=os.path.join(settings.STATIC_ROOT,'RFRONT.jpg')
    p.drawImage(bg,25,670,3.55*inch,2.20*inch)
    p.setFontSize(10)
    for i in data:
        p.setTitle(i.idno)
        p.setFillColor(colors.red)
        p.setFont('Helvetica-Bold',10)
        p.setFillColor(colors.red)
        p.drawString(75,709,str(i.idno))
        p.setFillColor(colors.black)
        p.setFontSize(6)
        # p.drawString(35,700,str(i.idno))

        bw=1.8*inch
        bh=.2*inch
        fn=f'{str(i.position)}'
        x=140
        y=689
        p.rect(140,685,bw,bh,fill=0,stroke=0)
        p.setFont("Helvetica-Bold",8)
        tw=p.stringWidth(str(fn),"Helvetica-Bold",8)
        scale=bw/tw
        p.saveState()
        p.translate(x,y+bh/2-12)
        p.scale(scale,1)
        p.setFillColor("black")
        p.drawString(0,0,str(fn))
        p.setFillColor("white")
        p.restoreState()

        try:
            # p.setFillAlpha(0.7)
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.photo)),36.3,718.7,76,74.67)
            
        except:
            pass

        try:
            # p.setFillAlpha(0.7)
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.signature)),31,682,90,20)
            
        except:
            pass

        p.setFillAlpha(1)
        p.setFillColor(colors.black)
        p.setFont('Helvetica-Bold',6)
        p.drawString(130,774.5,str(i.lastname))
        fj=f'{i.firstname} {i.extname}'
        p.drawString(130,759.5,fj)
        p.drawString(130,745.5,str(i.middlename))
        p.drawString(130,731,str(i.birthday.strftime('%B %d, %Y')))
        p.drawString(130,716,str(i.sex))
        p.setFont('Helvetica-Bold',5)
        bg=os.path.join(settings.STATIC_ROOT,'RBACK.jpg')
        p.drawImage(bg,320,670,3.48*inch,2.15*inch)
        centerstring(str(i.dateissue.strftime('%B %d, %Y')).upper(),808,p,-160)
        centerstring(' JUNE 30, 2028 ',808,p,-400)
        p.drawString(332,790,str(i.birthplace))
        p.drawString(332,772,str(i.gsis))
        p.drawString(515,772,str(i.sss))
        p.drawString(450,790,str(i.philhealth))
        # p.drawString(390,776,str(i.philsys))
        p.drawString(450,772,str(i.tin))
        p.drawString(415,772,str(i.blood))
        p.drawString(515,790,str(i.pagibig))
        # p.drawString(515,776,str(i.contact))
        p.setFont('Helvetica-Bold',6)
        centerstring(i.icoe,740,p,-290)
        centerstring(i.icoe_address,733,p,-290)
        centerstring(i.icoe_contact,726,p,-290)
        
        try:
            photo=os.path.join(settings.MEDIA_ROOT,str(i.photo))
            img=Image.open(photo)
            # mask=Image.new('L',img.size,0)
            # draw=ImageDraw.Draw(mask)
            # draw.ellipse((0,0)+img.size,fill=255)
            # cimg=os.path.join(settings.MEDIA_ROOT,str('temp/temp.png'))
            # img.putalpha(mask)
            # img.save(cimg)
            p.drawImage(img,37,709.8,width=77.5,height=72)
        except:
            pass
    
        p.setFillAlpha(1)
        p.setFontSize(6)
    p.showPage()
    p.save()
    return response


def regular_update(request,pk):
    jo=Regular_Information.objects.get(id=pk)
    if request.method=="POST":
        form=RegularForms(request.POST,request.FILES,instance=jo)
        if form.is_valid():
            form.save()
            return redirect('regular_list')
    else:
        form=RegularForms(instance=jo)
    return render(request,'regular/rupdate.html',{'form':form})

def regular_arta(request,pk):
    data=Regular_Information.objects.filter(id=pk)
    def centerstring(text,tv,p,alyn):
        tw=p.stringWidth(text)
        pw=p._pagesize[0]
        al=pw-(alyn)
        return p.drawString((al-tw)/2,tv,text)
    pagesize=[8.27*inch,2.5*inch]
    response=HttpResponse(content_type='application/pdf')
    response['Content-Disposition']='inline;filename='+f"{pk}"
    p=canvas.Canvas(response,pagesize=A4)
    bg=os.path.join(settings.STATIC_ROOT,'RARTA.jpg')
    p.drawImage(bg,30,450,3.30*inch,5.12*inch)
    p.setFontSize(10)
    for i in data:
        p.setTitle(i.idno)
        p.setFillColor(colors.white)
        p.setFont('Helvetica-Bold',10)
        # p.drawString(40,695,str(i.idno))
        p.setFontSize(14)
        def parag(c,text,x,y,wd):
            style=ParagraphStyle(fontSize=6,name='officestyle',leading=7,
                                 textColor=colors.HexColor("#C63209"),fontName='Helvetica-Bold',)
            pg=Paragraph(text,style)
            w,h=pg.wrap(wd,50)
            pg.drawOn(p,x,y)
        # if len(str(i.office)) < 35:
            
        #     p.drawString(35,680,str(i.office))
        # else:
        #     parag(p,str(i.office),35,673,120)
        # # p.drawString(35,675,str(i.office))
        bw=3.18*inch
        bh=.5*inch
        if i.middlename:
            fn=f' {str(i.firstname)} {str(i.middlename)[0]}. {str(i.lastname)} {str(i.extname)}'
        else:
            fn=f' {str(i.firstname)} {str(i.lastname)} {str(i.extname)}'
        x=30
        y=580
        # p.rect(30,580,bw,bh)
        p.setFont("Helvetica-Bold",20)
        tw=p.stringWidth(str(fn),"Helvetica-Bold",20)
        scale=bw/tw
        p.saveState()
        p.translate(x,y+bh/2-12)
        p.scale(scale,1.5)
        p.setFillColor("white")
        p.drawString(2,0,str(fn))
        p.restoreState()
        
        bw=2.22*inch
        bh=.5*inch
        # fn=f'{str(i.office)}'
        # x=33
        # y=548
        # # p.rect(30,580,bw,bh)
        # p.setFont("Helvetica-Bold",8)
        # tw=p.stringWidth(str(fn),"Helvetica-Bold",8)
        # scale=bw/tw
        # p.saveState()
        # p.translate(x,y+bh/2-12)
        # p.scale(scale,1.5)
        # p.setFillColor("#007F04")
        # p.drawString(0,0,str(fn))
        # p.restoreState()

        bw=3*inch
        bh=.4*inch
        pos=f'{str(i.position)}'
        x=40
        y=560
        # p.rect(30,580,bw,bh)
        p.setFont("Helvetica-Bold",10)
        tw=p.stringWidth(str(pos),"Helvetica-Bold",10   )
        scale=bw/tw
        p.saveState()
        p.translate(x,y+bh/2-12)
        p.scale(scale,1.5)
        p.setFillColor("#000000")
        p.drawString(0,0,str(pos))
        p.restoreState()
        def stext(c,x,y,w,h,t,fs):
            bw=w*inch
            bh=h*inch
            text=str(t)
            x=x
            y=y
            # p.rect(30,580,bw,bh)
            c.setFont("Helvetica-Bold",fs)
            tw=p.stringWidth(text,"Helvetica-Bold",fs)
            scale=bw/tw
            c.saveState()
            c.translate(x,y+bh/2-12)
            c.scale(scale,1.5)
            c.drawString(0,0,text)
            c.restoreState()
    # p.setFillColor("red")
    # stext(p,180,650,1,.5,str(i.idno),15)
    try:
            p.drawImage(os.path.join(settings.MEDIA_ROOT,str(i.photo)),101.56,625,95,111.5)
            # photo=os.path.join(settings.MEDIA_ROOT,str(i.photo))
            # img=Image.open(photo)
            # mask=Image.new('L',img.size,0)
            # draw=ImageDraw.Draw(mask)
            # draw.ellipse((0,0)+img.size,fill=1000)
            # cimg=os.path.join(settings.MEDIA_ROOT,str('temp/temp.png'))
            # img.putalpha(mask)
            # img.save(cimg)
            # p.drawImage(cimg,47,635,width=108,height=116,mask='auto')
    except:
            pass
    

    # PAGE 2

    bg=os.path.join(settings.STATIC_ROOT,'RARTA.jpg')
    p.drawImage(bg,290,450,3.30*inch,5.12*inch)
    p.setFontSize(10)
    for i in data:
        p.setTitle(i.idno)
        p.setFillColor(colors.red)
        p.setFont('Helvetica-Bold',10)
        # p.drawString(40,695,str(i.idno))
        p.setFontSize(14)
        bw=3.18*inch
        bh=.5*inch 
        if i.middlename:
            fn=f' {str(i.firstname)} {str(i.middlename)[0]}. {str(i.lastname)} {str(i.extname)}'
        else:
            fn=f' {str(i.firstname)} {str(i.lastname)} {str(i.extname)}'
        x=290
        y=580
        p.setFont("Helvetica-Bold",20)
        tw=p.stringWidth(str(fn),"Helvetica-Bold",20)
        scale=bw/tw
        p.saveState()
        p.translate(x,y+bh/2-12)
        p.scale(scale,1.5)
        p.setFillColor("white")
        p.drawString(2,0,str(fn))
        p.restoreState()
        
        # bw=3*inch
        # bh=.5*inch
        # fn=f'{str(i.office)}'
        # x=293
        # y=548
        # # p.rect(30,580,bw,bh)
        # p.setFont("Helvetica-Bold",8)
        # tw=p.stringWidth(str(fn),"Helvetica-Bold",8)
        # scale=bw/tw
        # p.saveState()
        # p.translate(x,y+bh/2-12)
        # p.scale(scale,1.5)
        # p.setFillColor("#007F04")
        # p.drawString(0,0,str(fn))
        # p.restoreState()

        bw=3*inch
        bh=.4*inch
        pos=f'{str(i.position)}'
        x=300
        y=560
        # p.rect(30,580,bw,bh)
        p.setFont("Helvetica-Bold",10)
        tw=p.stringWidth(str(pos),"Helvetica-Bold",10   )
        scale=bw/tw
        p.saveState()
        p.translate(x,y+bh/2-12)
        p.scale(scale,1.5)
        p.setFillColor("black")
        p.drawString(0,0,str(pos))
        p.restoreState()
        def stext(c,x,y,w,h,t,fs):
            bw=w*inch
            bh=h*inch
            text=str(t)
            x=x
            y=y
            # p.rect(30,580,bw,bh)
            c.setFont("Helvetica-Bold",fs)
            tw=p.stringWidth(text,"Helvetica-Bold",fs)
            scale=bw/tw
            c.saveState()
            c.translate(x,y+bh/2-12)
            c.scale(scale,1.5)
            c.drawString(0,0,text)
            c.restoreState()
    p.setFillColor("#FFFFFF")
    # stext(p,440,650,1,.5,str(i.idno),15)
    try:
            photo=os.path.join(settings.MEDIA_ROOT,str(i.photo))
            img=Image.open(photo)
            mask=Image.new('L',img.size,0)
            draw=ImageDraw.Draw(mask)
            draw.ellipse((0,0)+img.size,fill=1000)
            cimg=os.path.join(settings.MEDIA_ROOT,str('temp/temp.png'))
            img.putalpha(mask)
            img.save(cimg)
            p.drawImage(cimg,307,635,width=108,height=116,mask='auto')
    except:
            pass


    p.showPage()
    p.save()
    return response


def regular_idlist(request):
    data=Regular_Information.objects.all().order_by('office','idno')
    return render(request,'regular/ridlist.html',{'data':data})