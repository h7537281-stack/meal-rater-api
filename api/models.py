from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator,MinValueValidator
# MODELS:
#1-MEALS .
#2-RATING.
class Meal(models.Model):
    title=models.CharField(max_length=32)
    description=models.TextField(max_length=360)

    def no_of_ratings(self):
        
        ratings=Rating.objects.filter(meal=self)

        return len(ratings)
    
    def avg_rating(self):
        sum=0
        ratings=Rating.objects.filter(meal=self)
        for x in ratings:
            sum+=x.stars

        if len(ratings)>0:
            return sum / len(ratings)
        else:
            return 0
        

# يلي رح ترجعه او تظهره 
    def __str__(self):
        return self.title
    

#2-RATING 

class Rating(models.Model):
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)#هي ماخوذه من ال MEAL  يلي كتبناها
    user = models.ForeignKey(User, on_delete=models.CASCADE)# هي  في شي جاهز بال  DJANGO USER  استدعيناه بالمكتبات 
    stars = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])# تابع جاهز لحتى يقيم 

    def __str__(self):
        return self.meal.title  
    
    class Meta:
        unique_together = (('user', 'meal'),)# تابع جاهز لحتى  يقيم المستخدم الوجبة مرة وحدة 
        indexes = [
            models.Index(fields=['user', 'meal']),
        ]# نفس الشي 