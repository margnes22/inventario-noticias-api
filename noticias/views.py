import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.conf import settings

@api_view(['GET'])
def obtener_noticias(request):
    url = "https://newsapi.org/v2/everything"
    params = {
        'q': 'economia OR precios OR comercio OR inflacion OR mercado',
        'language': 'es',
        'sortBy': 'publishedAt',
        'pageSize': 10,
        'apiKey': settings.NEWS_API_KEY,
    }
    response = requests.get(url, params=params, timeout=10)
    data = response.json()

    noticias = []
    for art in data.get('articles', []):
        noticias.append({
            'titulo': art.get('title'),
            'descripcion': art.get('description'),
            'url': art.get('url'),
            'imagen': art.get('urlToImage'),
            'fecha': art.get('publishedAt'),
            'fuente': art.get('source', {}).get('name'),
        })

    return Response({'noticias': noticias})