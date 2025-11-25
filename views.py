from django.shortcuts import render

# Sadə statik səhifəni göstərən görünüş (view) funksiyası
def index(request):
    """
    Laboratoriya №4 üçün statik veb səhifəni göstərir.
    index.html şablonunu istifadə edir.
    """
    return render(request, 'static_page/index.html')
