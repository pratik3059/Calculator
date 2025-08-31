from django.shortcuts import render

def home(request):
    ans=''
    if request.method=="POST":
        
        try:
            n1=int(request.POST.get('num1'))
            n2=int(request.POST.get('num2'))
            operation=request.POST.get('operation')
            if operation=='+':
                ans=n1+n2
            elif operation=='-':
                ans=n1-n2
            elif operation=='*':
                ans=n1*n2
            elif operation=='/':
                if n2!=0:
                  ans=n1/n2
                else:
                    ans='Not Divisible By Zero'
        except:
            pass
    return render(request,'home.html',{'Answer':ans})
