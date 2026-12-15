from django.http import HttpResponse


def main(request):
    return HttpResponse("TODO: halaman main")


def hit(request):
    return HttpResponse("TODO: aksi hit")


def stand(request):
    return HttpResponse("TODO: aksi stand")