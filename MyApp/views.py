from django.shortcuts import render
from django.views.generic import View
import json
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

# Create your views here.

@method_decorator(csrf_exempt, name='dispatch')
class ProfitView(View):
    def post(self, request):
        data = json.loads(request.body)
        cost_price = data.get("cost_price")
        selling_price = data.get("selling_price")
        profit = selling_price - cost_price
        result = {
            "cost_price" : cost_price,
            "selling_price" : selling_price,
            "profit" : profit
        }
        return JsonResponse(result)