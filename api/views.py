from rest_framework import  request, status , viewsets
from .models import Meal, Rating
from .serializers import MealSerializer,RatingSerializer,UserSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.http import request
from django.contrib.auth.models import User
from rest_framework.authentication import TokenAuthentication
from rest_framework import permissions
from rest_framework.permissions import AllowAny , IsAuthenticated,IsAdminUser,IsAuthenticatedOrReadOnly
from rest_framework.authtoken.models import Token
#http://127.0.0.1:8000/api/users/:get and post 
# فيني ضيف مستخدم بطريقة امنة يعني حدا معين يلي فيه يضيف او شوف المستخدمين بس انا 

class UserViewSet(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer
    #مو اي حدا يفوت 
    authentication_classes=(TokenAuthentication, )
    #يلي يفوت شو ممكن يعمل 
    permission_classes=(AllowAny,)

     #مشان كل ما يعمل مستخدم يعمل  اله  token
    def create(self, request, *args, **kwargs):
        serializer=self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        token, created=Token.objects.get_or_create(user=serializer.instance)
        return Response({
            'token': token.key,
            },
            status=status.HTTP_201_CREATED)
    def list(self, request, *args, **kwargs):
        response={
            'message':'u canot create rating '
        
        }
        return Response(response, status=status.HTTP_400_BAD_REQUEST)
    

       
       


class MealViewSet(viewsets.ModelViewSet):
    queryset=Meal.objects.all()
    serializer_class=MealSerializer
    #مو اي حدا يفوت 
    authentication_classes=(TokenAuthentication, )
    #يلي يفوت شو ممكن يعمل 
    permission_classes=(IsAuthenticated,)

#http://127.0.0.1:8000/api/meals/2/rate_meal/==post 
#هاد التابع يخلينا نقيم  وجبة محددة من خلال pk
#يا انو نحنا قيمناها وبدنا نعدل التقييم يا نقيمها من اول جديد يا عند نفس المستخدم او مستخدم جديد 
#يلي تاخدو بال  post man form data body is stars and username 
# ما تاخد ال  meal  لانو اساسا محددينها من الموقع نفسه 
#مطلوب مني بال postman  بس مرق stars  
# لان انا بال headers  ممرقة ال  username , password
    @action(detail=True, methods=['post'])
    def rate_meal(self, request ,pk=None):
        if 'stars' in request.data:
            '''
            create or update
            '''
            meal=Meal.objects.get(id=pk)
            stars=request.data['stars']
            user=request.user
            print(user)
        

            try:
                #update
                rating=Rating.objects.get(user=user.id, meal=meal.id)  #specfic rate
                rating.stars=stars
                rating.save()
                serializer=RatingSerializer(rating, many=False)
                json={
                    'message':'Meal is updated',
                    'result':serializer.data

                }
                return Response(json,status=status.HTTP_400_BAD_REQUEST)
            except:
                #create
                rating=Rating.objects.create(stars=stars, meal=meal, user=user)
                serializer=RatingSerializer(rating, many=False)
                json={
                    'message':'Meal is created',
                    'result':serializer.data

                }
                return Response(json,status=status.HTTP_200_OK)
        else:
            json={
                'message':'stars not found'
            }
            return Response(json, status=status.HTTP_400_BAD_REQUEST)

        







class RatingViewSet(viewsets.ModelViewSet):
    queryset=Rating.objects.all()
    serializer_class=RatingSerializer
    #مو اي حدا يفوت 
    authentication_classes=(TokenAuthentication, )
    #يلي يفوت شو ممكن يعمل 
    permission_classes=(IsAuthenticated)
#مو اي حدا فيو يعمل تعديل او ادخال
    def update(self, request, *args, **kwargs):
        response={
            'message':'invalid update or create '
        }

        return Response(response, status=status.HTTP_400_BAD_REQUEST)
    
    def create(self, request, *args, **kwargs):
        response={
            'message':'invalid update or create '
        }

        return Response(response, status=status.HTTP_400_BAD_REQUEST)
    