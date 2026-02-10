from django.shortcuts import render
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response


def index(request):
    # Ачкычты түз эле бул жерге жазалы, эч кандай боштуксуз
    api_key = "19760777e38318e87494f69742416f58"
    weather_data = None

    if request.method == 'POST':
        city = request.POST.get('city')
        if city:
            # Шилтемени форматтоо
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"

            try:
                response = requests.get(url)
                r = response.json()

                print(f"DEBUG: {r}")  # Терминалга эмне келип жатканын көрөбүз

                if r.get('cod') == 200:
                    weather_data = {
                        'city': city,
                        'temperature': r['main']['temp'],
                        'description': r['weather'][0]['description'],
                        'icon': r['weather'][0]['icon'],
                    }
                else:
                    # Эгер ката болсо, API өзү эмне деп жатканын көрөбүз
                    weather_data = {'error': f"Ката: {r.get('message')}"}
            except Exception as e:
                weather_data = {'error': "Интернетке байланышуу үзүлдү."}

    return render(request, 'weather_app/index.html', {'weather': weather_data})


@api_view(['GET'])
def weather_api(request, city):
    api_key = "19760777e38318e87494f69742416f58"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
    response = requests.get(url).json()
    return Response(response)