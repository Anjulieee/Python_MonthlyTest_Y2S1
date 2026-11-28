from django.shortcuts import render, redirect
from django.contrib import messages
items = []

# Create your views here.

validUser = 'Julie'
validPWD = 'julie123'
def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        if username and password:
            if (username == validUser and password == validPWD):
                messages.success(request, 'You have sucessfully login.')
                request.session['username'] = username
                request.session['login'] = True
                return redirect('dashboard')
            else:
                messages.error(request, 'Wrong username or password.')
                return redirect('login')
        else:
            messages.error(request, 'Username and Password must be input.')
            return redirect('login')
    return render(request, 'login.html')

def dashboard(request):
    if not request.session.get('username'):
        return redirect('login')
    items = request.session.get('items', [])
    context = {
        'items': items
    }
    return render(request, 'dashboard.html', context)

def logout(request):
    if not request.session.get('login'):
        return redirect('login')
    request.session.flush()
    return redirect('login')

def addStocks(request):
    if not request.session.get('login'):
        return redirect('login')
    items = request.session.get('items', [])
    if request.method == "POST":
        name = request.POST.get('name')
        brand = request.POST.get('brand')
        size = request.POST.get('size')
        price = request.POST.get('price')
        stocks = request.POST.get('stocks')
        itemid = len(items) + 1
        items.append({'id':itemid, 'name':name, 'brand':brand,'size':size, 'price':price, 'stocks':stocks})
        request.session['items'] = items
        request.session.modified = True
        messages.success(request, 'Your new stock has been added.')
        return redirect('dashboard')
    return render(request, 'addStocks.html')

def deleteStocks(request, itemid):
    if not request.session.get('login'):
        return redirect('login')
    items = request.session.get('items', [])
    items = [i for i in items if i['id'] != itemid]
    request.session['items'] = items
    return redirect('dashboard')

def editStocks(request, itemid):
    if not request.session.get('login'):
        return redirect('login')
    items = request.session.get('items', [])
    item = next((i for i in items if i['id'] == itemid), None)
    if request.method == "POST":
        item['name'] = request.POST.get('name')
        item['brand'] = request.POST.get('brand')
        item['size'] = request.POST.get('size')
        item['price'] = request.POST.get('price')
        item['stocks'] = request.POST.get('stocks')

        request.session['items'] = items
        request.session.modified = True
        messages.success(request, 'Your item updated sucessfully.')
        return redirect('dashboard')
    return render(request, 'editStocks.html', {'item':item})