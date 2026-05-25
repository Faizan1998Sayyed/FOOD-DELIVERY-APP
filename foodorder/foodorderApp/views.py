from django.shortcuts import render

# Create your views here.

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from foodorderApp.models import *
from foodorderApp.serializer import *

@api_view(["GET"]) 
def fetch_all_meals(request):
  try :
    meals_obj_list = MenuItem.objects.all()

#     add_menu = [
#   {
#     "id": "m1",
#     "name": "Mac & Cheese",
#     "price": "8.99",
#     "description": "Creamy cheddar cheese mixed with perfectly cooked macaroni, topped with crispy breadcrumbs. A classic comfort food.",
#     "image": "images/mac-and-cheese.jpg"
#   },
#   {
#     "id": "m2",
#     "name": "Margherita Pizza",
#     "price": "12.99",
#     "description": "A classic pizza with fresh mozzarella, tomatoes, and basil on a thin and crispy crust.",
#     "image": "images/margherita-pizza.jpg"
#   },
#   {
#     "id": "m3",
#     "name": "Caesar Salad",
#     "price": "7.99",
#     "description": "Romaine lettuce tossed in Caesar dressing, topped with croutons and parmesan shavings.",
#     "image": "images/caesar-salad.jpg"
#   },
#   {
#     "id": "m4",
#     "name": "Spaghetti Carbonara",
#     "price": "10.99",
#     "description": "Al dente spaghetti with a creamy sauce made from egg yolk, pecorino cheese, pancetta, and pepper.",
#     "image": "images/spaghetti-carbonara.jpg"
#   },
#   {
#     "id": "m5",
#     "name": "Veggie Burger",
#     "price": "9.99",
#     "description": "A juicy veggie patty served on a whole grain bun with lettuce, tomato, and a tangy sauce.",
#     "image": "images/veggie-burger.jpg"
#   },
#   {
#     "id": "m6",
#     "name": "Grilled Chicken Sandwich",
#     "price": "10.99",
#     "description": "Tender grilled chicken breast with avocado, bacon, lettuce, and honey mustard on a toasted bun.",
#     "image": "images/grilled-chicken-sandwich.jpg"
#   },
#   {
#     "id": "m7",
#     "name": "Steak Frites",
#     "price": "17.99",
#     "description": "Succulent steak cooked to your preference, served with crispy golden fries and herb butter.",
#     "image": "images/steak-frites.jpg"
#   },
#   {
#     "id": "m8",
#     "name": "Sushi Roll Platter",
#     "price": "15.99",
#     "description": "An assortment of fresh sushi rolls including California, Spicy Tuna, and Eel Avocado.",
#     "image": "images/sushi-roll-platter.jpg"
#   },
#   {
#     "id": "m9",
#     "name": "Chicken Curry",
#     "price": "13.99",
#     "description": "Tender pieces of chicken simmered in a rich and aromatic curry sauce, served with basmati rice.",
#     "image": "images/chicken-curry.jpg"
#   },
#   {
#     "id": "m10",
#     "name": "Vegan Buddha Bowl",
#     "price": "11.99",
#     "description": "A hearty bowl filled with quinoa, roasted veggies, avocado, and a tahini dressing.",
#     "image": "images/vegan-buddha-bowl.jpg"
#   },
#   {
#     "id": "m11",
#     "name": "Seafood Paella",
#     "price": "19.99",
#     "description": "A Spanish delicacy filled with saffron-infused rice, shrimp, mussels, and chorizo.",
#     "image": "images/seafood-paella.jpg"
#   },
#   {
#     "id": "m12",
#     "name": "Pancake Stack",
#     "price": "8.99",
#     "description": "Fluffy pancakes stacked high, drizzled with maple syrup and topped with fresh berries.",
#     "image": "images/pancake-stack.jpg"
#   },
#   {
#     "id": "m13",
#     "name": "Miso Ramen",
#     "price": "12.99",
#     "description": "A warming bowl of ramen with miso broth, tender pork, soft-boiled egg, and green onions.",
#     "image": "images/miso-ramen.jpg"
#   },
#   {
#     "id": "m14",
#     "name": "Beef Tacos",
#     "price": "9.99",
#     "description": "Three soft tortillas filled with seasoned beef, fresh salsa, cheese, and sour cream.",
#     "image": "images/beef-tacos.jpg"
#   },
#   {
#     "id": "m15",
#     "name": "Chocolate Brownie",
#     "price": "5.99",
#     "description": "A rich and fudgy brownie, topped with a scoop of vanilla ice cream and chocolate sauce.",
#     "image": "images/chocolate-brownie.jpg"
#   },
#   {
#     "id": "m16",
#     "name": "Lobster Bisque",
#     "price": "14.99",
#     "description": "A creamy soup made from lobster stock, aromatic vegetables, and a touch of brandy.",
#     "image": "images/lobster-bisque.jpg"
#   },
#   {
#     "id": "m17",
#     "name": "Mushroom Risotto",
#     "price": "13.99",
#     "description": "Creamy Arborio rice cooked with a medley of wild mushrooms and finished with parmesan.",
#     "image": "images/mushroom-risotto.jpg"
#   },
#   {
#     "id": "m18",
#     "name": "Eggplant Parmesan",
#     "price": "11.99",
#     "description": "Layers of breaded eggplant, marinara sauce, and melted mozzarella and parmesan cheeses.",
#     "image": "images/eggplant-parmesan.jpg"
#   },
#   {
#     "id": "m19",
#     "name": "Lemon Cheesecake",
#     "price": "6.99",
#     "description": "A creamy cheesecake with a tangy lemon flavor, served on a crumbly biscuit base.",
#     "image": "images/lemon-cheesecake.jpg"
#   },
#   {
#     "id": "m20",
#     "name": "Falafel Wrap",
#     "price": "8.99",
#     "description": "Crispy falafels wrapped in a warm pita with lettuce, tomatoes, and a tahini sauce.",
#     "image": "images/falafel-wrap.jpg"
#   }
# ]


    # for i in add_menu :
    #    data = MenuItem.objects.create(id = i.id , name=  i.name,description = i.description , image=i.image)
    #    data.save()

    return Response({"status":"success","data":list(meals_obj_list.values())},status=status.HTTP_200_OK)
  except Exception as e :
    print("Error",e)
    return Response({"status":"error","error_message":"unable to fetch meal"},status=status.HTTP_400_BAD_REQUEST)
  



@api_view(['POST'])
def create_order(request):
    order_data = request.data.get('order', {})

    if not order_data or not order_data.get('items'):
        return Response({'message': 'Missing data.'}, status=status.HTTP_400_BAD_REQUEST)

    customer = order_data.get('customer', {})
    required_fields = ['email', 'name', 'street', 'postal_code', 'city']

    if any(not customer.get(field) or (field == 'email' and '@' not in customer.get(field)) for field in required_fields):
        return Response({
            'message': 'Missing data: Email, name, street, postal code or city is missing.'
        }, status=status.HTTP_400_BAD_REQUEST)

    serializer = OrderSerializer(data=order_data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def login(request):
  try :
      user_name = request.data.get("username",None)
      password = request.data.get("password",None)
      # print(user_name,password)
      if not user_name or not password :
        return Response({"status":"error","error_message":"username and password are mandatory"},status=status.HTTP_400_BAD_REQUEST)
      if user_name == "admin" and password == 'admin@123':
        return Response({"status":"success","message":"login Successfully"},status=status.HTTP_200_OK)
      
      return Response({"status":"error","error_message":"Invalid username or  Password"},status=status.HTTP_400_BAD_REQUEST)
  except Exception as e :
    print("E",e)
    return Response({"status":"error","error_message":"unable to login try again later"},status=status.HTTP_400_BAD_REQUEST)
  




@api_view(['POST'])
def add_food_item(request):
    try:
        print(request.data,"request.data")
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        image = request.FILES.get('image')  # For file uploads

        # Create a dictionary to pass to the serializer
        request_data = {
            'name': name,
            'description': description,
            'price': price,
            'image': image,  # image should be an InMemoryUploadedFile object
        }
        existing_count= MenuItem.objects.all().count()

        request_data['id'] = 'm'+str(existing_count+2)

        serializer = MenuItemSerializer(data=request_data)
        
        if serializer.is_valid():
            serializer.save()
            return Response({"status": "success", "data": serializer.data}, status=status.HTTP_201_CREATED)
        return Response({"status": "error", "error_message": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({"status": "error", "error_message": str(e)}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_food_item(request, item_id):
    try:
        menu_item = MenuItem.objects.get(id=item_id)
        menu_item.delete()
        return Response({"status": "success", "message": "Item deleted successfully"}, status=status.HTTP_200_OK)
    except MenuItem.DoesNotExist:
        return Response({"status": "error", "error_message": "Item not found"}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"status": "error", "error_message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['PATCH'])
def update_food_item(request, item_id):
    try:
        # Get menu item
        menu_item = MenuItem.objects.get(id=item_id)

        # Copy request data
        data = request.data.copy()

        # Handle image safely
        image = request.data.get("image")

        # If image is a URL/string
        if isinstance(image, str):
            data['image'] = image.split("/")[-1]

        # Update serializer
        serializer = MenuItemSerializer(
            menu_item,
            data=data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "status": "success",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {
                "status": "error",
                "error_message": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    except MenuItem.DoesNotExist:
        return Response(
            {
                "status": "error",
                "error_message": "Item not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )

    except Exception as e:
        return Response(
            {
                "status": "error",
                "error_message": str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )