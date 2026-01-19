from django.views import View
from django.shortcuts import render, redirect
from .models import Airport, AirportRoute
from .forms import AirportRouteForm


class HomeView(View):
    def get(self, request):
        airports = Airport.objects.all()
        return render(request, 'home.html', {'airports': airports})


class AddRouteView(View):
    def get(self, request):
        form = AirportRouteForm()
        return render(request, 'add_route.html', {'form': form})

    def post(self, request):
        form = AirportRouteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add')
        return render(request, 'add_route.html', {'form': form})


class FindNthNodeView(View):
    def get(self, request):
        return render(request, 'find_nth.html')

    def post(self, request):
        result = None
        position = request.POST.get('position')
        n = int(request.POST.get('n'))

        routes = AirportRoute.objects.filter(
            position=position
        ).order_by('id')

        if routes.count() >= n:
            result = routes[n - 1]

        return render(request, 'find_nth.html', {'result': result})


class LongestRouteView(View):
    def get(self, request):
        route = AirportRoute.objects.order_by('-duration').first()
        return render(request, 'long.html', {'route': route})


class ShortestRouteView(View):
    def get(self, request):
        return render(request, 'short.html')

    def post(self, request):
        route = None
        start = request.POST.get('start')
        end = request.POST.get('end')

        route = AirportRoute.objects.filter(
            parent__code=start,
            child__code=end
        ).order_by('duration').first()

        return render(request, 'short.html', {'route': route})


