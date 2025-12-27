from django.shortcuts import render
from django.http import JsonResponse

from main import models, documents

# Create your views here.



def home(request):
    if request.method == 'GET':
        
        response = {
             "status": 200,
            "data": [],
            "message": "Products retrieved"
        }

        search_query = request.GET.get('query')
        if not search_query:
            return JsonResponse(response)
        
        product_documents = documents.ProductDocument.search().query(
            'multi_match', 
            query=search_query,
            fields=[
                'name',
                'brand',
                'category',
                'description'
            ],
            fuzziness='AUTO'
        )

        product_documents = product_documents.execute()

        for hit in product_documents:           
            response['data'].append({
                "name": hit.name,
                "description": hit.description,
                "price": hit.price,
                "category": hit.category,
                "brand": {
                    "name": hit.brand.name,
                    "website": hit.brand.website,
                    "started_in": hit.brand.started_in
                }
            })
        
        return JsonResponse(response)

        