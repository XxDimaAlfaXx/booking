from django.db import models



class Apartment(models.Model):
    TYPE_ROOM_CHOICES = [
            ('single', 'Одиночний номер'),
            ('double', 'Двомісний номер'),  
            ('suite', 'Люкс'),
            ('family', 'Сімейний номер'),
            ('studio', 'Студія'),
            ('penthouse', 'Пентхаус'),        
        ]


    name = models.CharField(max_length=100, verbose_name="Назва")
    image = models.ImageField(upload_to='apartments/',null=True, blank=True,verbose_name="Зображення")
    description = models.TextField(null=True, blank=True,verbose_name="Опис")
    location = models.CharField(max_length=100, verbose_name="Локація")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна")
    capacity = models.IntegerField(default=1, verbose_name="Місткість")

    type_room = models.CharField(max_length=50, choices=TYPE_ROOM_CHOICES,null=True, blank=True,verbose_name="Тип номера")

    
    def __str__(self):
        return f"{self.name} - {self.location} - {self.price}$ - {self.capacity} people - {self.type_room}"

    class Meta:
        verbose_name = "Апартаменти"
        verbose_name_plural = "Апартаменти"
        ordering = ['name', 'price']


class Booking(models.Model):
    apartment = models.ForeignKey(Apartment, on_delete=models.CASCADE,verbose_name="Апартаменти")
    check_in = models.DateTimeField(verbose_name="Дата заселення")
    check_out = models.DateTimeField(verbose_name="Дата виселення")






    name = models.CharField(max_length=100, verbose_name="Ім'я")
    surname = models.CharField(max_length=100, verbose_name="Прізвище")
    email = models.EmailField(verbose_name="Email")
    phone= models.CharField(max_length=20, verbose_name="Телефон")


    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Загальна ціна")
    created_at = models.DateTimeField(auto_now_add=True,verbose_name="Дата створення")

    user = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, blank=True)



    def __str__(self):
        return f"Booking for {self.name} {self.surname} - {self.apartment.name} from {self.check_in} to {self.check_out}"


    class Meta:
        verbose_name = "Бронювання"
        verbose_name_plural = "Бронювання" 
        ordering = ['-created_at']