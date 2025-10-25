from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.views import View

from .forms import ProductForm
from .models import Product

class Home(View):
    def get(self,request):
        return render(request,'hello.html',{})
    

class ProductList(View):
    def get(self,request):
        products=Product.objects.all()
        return render(request,'listproducts.html',{'produits':products})
    
class ProductDetails(View):
    def get(self,request,idprod):
        product=Product.objects.get(id=idprod)
        return render(request,'productDetails.html',{'produit':product})
    
class ProductCreate(View):
    def get(self,request):
        form=ProductForm()
        return render(request,'productCreate.html',{'form':form})
    def post(self,request):
        form = ProductForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/products/')
        return render(request,'productCreate.html',{'form':form})
 
class ProductUpdate(View):
    def get(self,request,id):
        product=Product.objects.get(id=id)
        form = ProductForm(instance=product)
        return render(request, 'productCreate.html',{'form':form})
    
    def post(self , request ,id):
        product = Product.objects.get(id=id)
        form = ProductForm(request.POST,request.FILES,instance=product)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/products/')
        return render(request, 'productCreate.html',{'form':form})

class ProductDelete(View):
    def get(self , request,id ):
        product = Product.objects.get(id=id)
        product.delete()
        return HttpResponseRedirect('/products/')
    