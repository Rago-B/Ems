from django.shortcuts import render ,redirect
from .models import Visitor
from django.utils import timezone
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
def visitor_management (request):

    return render (request,'visitor_management/dashboard.html')


def view_visitors(request):
      visitors=Visitor.objects.all().order_by('check_in')
      context = {
        'visitors':visitors
       }
      for v in visitors :
            print(f"Name: {v.name} | College: {v.college_name} | Year: {v.passed_out_year} | Phone: {v.phone}")


      print(context)
      return render(request,'visitor_management/view_visitors.html',context)



from django.shortcuts import render, redirect
from django.utils import timezone
from .models import Visitor

def add_visitor_form(request):
    # 1. When the user clicks the submit button:
    if request.method == 'POST':
        # Grab the text values from the HTML input fields
        v_name = request.POST.get('name')
        v_phone = request.POST.get('phone')
        v_email = request.POST.get('email')
        v_college = request.POST.get('college_name')
        v_year = request.POST.get('passed_out_year')
        v_purpose = request.POST.get('purpose')
        v_profile_photo=request.FILES.get('profile_photo')

        # 2. Save the new visitor into your database model
        Visitor.objects.create(
            name=v_name,
            phone=v_phone,
            email=v_email,
            profile_photo=v_profile_photo,
            college_name=v_college if v_college else "",
            passed_out_year=int(v_year) if v_year else None,
            purpose=v_purpose,
            check_in=timezone.now()  # Automatically sets the arrival time right now
        )

        return redirect('viewvisitors')

    return render(request, 'visitor_management/add_visitors.html')


def edit_visitors(request):
     visitors=Visitor.objects.all().order_by('check_in')

     context={
          'visitors':visitors
     }
     
     return render(request,'visitor_management/edit_visitors.html',context)



from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Visitor

def api_delete_visitor(request, visitor_id):
    if request.method == "POST":
        visitor = get_object_or_404(Visitor, id=visitor_id)
        visitor.delete()
        
        return JsonResponse({"success": True, "message": "Visitor removed from database."})
        
    return JsonResponse({"success": False, "message": "Invalid method."}, status=400)
