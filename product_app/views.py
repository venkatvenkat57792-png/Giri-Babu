from django.shortcuts import render

from .models import ProductModel

# Create your views here.


def add_product(request):
    """
    this function will take the data from client
    and save into the database
    :param request:  data of the product from the form
    :return: A message with status
    """

    if request.method=="POST":
        p_name=request.POST.get("p_name")
        p_type=request.POST.get("p_type")
        p_price=request.POST.get("p_price")
        p_quantity=request.POST.get("p_quantity")
        obj=ProductModel.objects.create(
            p_name=p_name,
            p_type=p_type,
            p_price=p_price,
            p_quantity=p_quantity
        )
        return render(request,"success.html",
                      {"message":"Product Added Successfully"})
    return render(request,"product_form.html")


def view_all_product(request):
    """
    this function will return the list of all the products
    :param request: No params
    :return: list of products
    """

    data=ProductModel.objects.all().values()
    return render(request,"product_list.html",{
        "product_data":list(data)
    })



def delete_by_id(request,id):
    """
    this function takes the id a params and delete the
    respective object
    :param request:
    :param id:
    :return:
    """
    if request.method=='POST':
        data=ProductModel.objects.get(id=id)
        data.delete()
        return render(request,"success.html",{
            "message":"User deleted"
        })
    return render(request,"")



def add_to_cart(reqeust,id):
        """

        :param reqeust: id
        :param id: product id
        :return: it will return the message
        """