from django.shortcuts import render 
from django.contrib import messages
import requests
import datetime
    
def home(request):
    
    if 'city' in request.POST:
         city = request.POST['city']
    else:
        city = 'indore'     
        
    url = 'https://api.openweathermap.org/data/2.5/weather?q=(city)&appid=95c9c6eab7ea5475d073649ff78be209'
    PARAMS = {'unit':'metric'}
    
    API_KEY = 'AIzaSyAYBBQ0nPSEqC_55BlmuyoInT6CWVQRUi8'
    SEARCH_ENGINE_ID = '26cd83dd9c4724988'
    
    querry = city + "1920*1080"
    page = 1
    start = (page-1) * 10 + 1
    searchType = 'image'
    city_url =f"https://www.googleapis.com/customsearch/v1?=key={API_KEY}&cx={SEARCH_ENGINE_ID}&q={querry}&start={start}&searchType={searchType}&imgSize=large"
    
    data = requests.get(city_url).json()
    count = 1
    search_items = data.get("items")
    image_url = search_items[0]['link']
    
    try:
        data = requests.get(url,PARAMS).json()
    
        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        
        day = datetime.date.today()
    
    
        return render(request,'weatherapp/index.html',{'description':description,'icon':icon,'temp':temp,'day':day,'city':city,'exception_occurred':False,'image_url':image_url })
    
    except:
        exception_occured = True
        messages.error(request,'enter data is not available to API')
        day=datetime.date.today()
        
        return render(request,'weatherapp/index.html',{'description':description,'icon':'0ld','temp':temp,'day':day,'city':'indore','exception_occurred':True },)