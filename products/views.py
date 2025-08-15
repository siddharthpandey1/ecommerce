from django.shortcuts import render,redirect
from .models import *
# Create your views here.
def products(request):
    if request.method=="POST":
        data=request.POST

        product_name=data.get('product_name')
        product_description=data.get('product_description')
        product_image=request.FILES.get('product_image')
        product_price=data.get('product_price')
        product_stock=data.get('product_stock')
   


        print(product_name)
        print(product_description)
        print(product_image)
        print(product_price)
        print(product_stock)

        Products.objects.create(
            product_name=product_name,
            product_description=product_description,
            product_image=product_image,
            product_price=product_price,
            product_stock=product_stock
        )
        return redirect('/')

    queryset=Products.objects.all()

    if request.GET.get('search'):
        queryset=queryset.filter(product_name__icontains=request.GET.get('search'))


    context={'product':queryset}
    return render(request,'product_list.html',context)


def delete_product(request,id):
    queryset=Products.objects.get(id=id)
    queryset.delete()
    return redirect('/')




def update_product(request,id):
    queryset=Products.objects.get(id=id)
    if request.method=="POST":
        data=request.POST


        product_name=data.get('product_name')
        product_description=data.get('product_description')
        product_image=request.FILES.get('product_image')
        product_price=data.get('product_price')
        product_stock=data.get('product_stock')

        queryset.product_name=product_name
        queryset.product_description=product_description
        queryset.product_price=product_price
        queryset.product_stock=product_stock


        if product_image:
            queryset.product_image=product_image

        queryset.save()
        return redirect('/')
    

    context={'product':queryset}
    return render(request,"update_product.html",context)
