from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Prestamo

@login_required 
def mis_prestamos(request):
    
    prestamos = Prestamo.objects.filter(usuario=request.user)
    return render(request, 'prestamos/mis_prestamos.html', {'prestamos': prestamos})