from django.shortcuts import render
from django.http.response import HttpResponse
from django.http.request import HttpRequest
from django.http import Http404
from pyowm.owm import OWM
import requests
import pycountry
owm = OWM('0dca9e904717be04d419855eeaa35f18')

# Create your views here.



def index(request: HttpRequest):
    mgr = owm.weather_manager()
    reg = owm.city_id_registry()
    
    city = request.GET.get('city')
    country_code = request.GET.get('code')

    if city:
        if country_code:
            matches = reg.ids_for(city_name=city, country=country_code, matching='exact')
        else:
            matches = reg.ids_for(city_name=city, matching='exact')
        print(matches)

        if len(matches) == 0:
            raise Http404("No such city.")
        else:
            target = matches[0]
        search_for = f"{target[1]},{target[2]}"
        daily_forecast = mgr.forecast_at_place(search_for, 'daily', limit=5)
        three_h_forecast = mgr.forecast_at_place(search_for, '3h')

        # Country name by countey code
        country_code = target[2]
        country = pycountry.countries.get(alpha_2=country_code)
        country_name = country.name
        target = f"{target[1]}, {country_name}"

        



    else:

        ip = request.META.get('REMOTE_ADDR')
        print(ip)

        geo = requests.get(f"http://ip-api.com/json/{ip}").json()
        

        if geo["status"] == 'success':
            search_for = f"{geo["city"]},{geo["countryCode"]}"
            daily_forecast = mgr.forecast_at_place(search_for, 'daily', limit=5)
            three_h_forecast = mgr.forecast_at_place(search_for, '3h')
            target = f"{geo["city"]}, {geo["country"]}"
        else:
            search_for = "Kyiv,UA"
            daily_forecast = mgr.forecast_at_place(search_for, 'daily', limit=5)
            three_h_forecast = mgr.forecast_at_place(search_for, '3h')
            target = "Kyiv, Ukraine"

    # {'status': 'success',
    #  'country': 'Ukraine',
    #  'countryCode': 'UA',
    #  'region': '30',
    #  'regionName': 'Kyiv City',
    #  'city': 'Kyiv',
    #  'zip': '03127',
    #  'lat': 50.458,
    #  'lon': 30.5303,
    #  'timezone': 'Europe/Kyiv',
    #  'isp': 'Lanet Network',
    #  'org': 'Lanet Network Ltd',
    #  'as': 'AS39608 Lanet Network Ltd',
    #  'query': '176.36.208.47'
    # }

    data = {
        "daily": daily_forecast.forecast.to_dict(),
        "three_h": three_h_forecast.forecast.to_dict(),
        "target": target
    }

    return render(request, "weather/index.html", context=data)
    return HttpResponse("hello world")