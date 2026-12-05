from django.http import JsonResponse


def Api(request):
    return JsonResponse({'message': 'Api is Running'})