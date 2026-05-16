from django.shortcuts import render

def item_list(request):
    return render(request, 'inventory/pages/item_list.html')

def add_item(request):  
    return render(request, 'pages/AddItem.html')