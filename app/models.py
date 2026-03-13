from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField

# Create your models here.

class CustomUser(AbstractUser):
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Аватар')
    phone = PhoneNumberField(region='RU', blank=True, null=True, verbose_name='Номер телефона')
    
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
    
    def __str__(self):
        return self.username
    
    @property
    def avatar_url(self):
        if self.avatar and hasattr(self.avatar, 'url'):
            return self.avatar.url
        return '/static/images/default-avatar.png'
    
class FeedBack(models.Model):
    name = models.CharField(max_length=20, verbose_name='Имя')
    email = models.EmailField(max_length=200, verbose_name='Электронная почта')
    phone = PhoneNumberField(region='RU' ,unique=False, blank=True, null=True, verbose_name='Номер телефона')
    text = models.TextField(max_length=255, verbose_name='Сообщение')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата отправки')
    is_processed = models.BooleanField(default=False, verbose_name='Обработано')
    
    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"Сообщение от {self.name} ({self.created_at.strftime('%d.%m.%Y')})"

class Team(models.Model):
    name = models.CharField(max_length=20, verbose_name='Имя')
    pos = models.CharField(max_length=20, verbose_name='Должность')
    avatar = models.ImageField(upload_to='team/', null=True, blank=True)
    
    class Meta:
        verbose_name = 'Работник'
        verbose_name_plural = 'Команда'
        
    def __str__(self):
        return self.name

class Posts(models.Model):
    title = models.CharField(max_length=50)
    text = models.CharField(max_length=150)
    image = models.ImageField(upload_to='news_images/')
    date = models.DateField()
    
    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        
    def __str__(self):
        return self.title

class Owner(models.Model):
    OWNER_TYPES = [
        ('individual', 'Физическое лицо'),
        ('legal', 'Юридическое лицо'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='Наименование')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    email = models.EmailField(verbose_name='Email')
    owner_type = models.CharField(max_length=20, choices=OWNER_TYPES, verbose_name='Тип собственника')
    inn = models.CharField(max_length=12, verbose_name='ИНН', blank=True, null=True)
    address = models.TextField(verbose_name='Адрес')
    
    class Meta:
        verbose_name = 'Собственник'
        verbose_name_plural = 'Собственники'
        
    def __str__(self):
        return self.name

class Property(models.Model):
    PROPERTY_TYPES = [
        ('apartment', 'Квартира'),
        ('house', 'Дом'),
        ('commercial', 'Коммерческая недвижимость'),
        ('land', 'Земельный участок'),
    ]
    
    STATUS_CHOICES = [
        ('for_sale', 'Продажа'),
        ('for_rent', 'Аренда'),
        ('sold', 'Продано'),
        ('rented', 'Сдано'),
    ]
    
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, related_name='properties', verbose_name='Собственник')
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES, verbose_name='Тип недвижимости')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='for_sale', verbose_name='Статус')
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    description = models.TextField(verbose_name='Описание')
    address = models.CharField(max_length=200, verbose_name='Адрес')
    area = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Площадь (м²)')
    rooms = models.IntegerField(verbose_name='Количество комнат')
    floor = models.IntegerField(verbose_name='Этаж', blank=True, null=True)
    total_floors = models.IntegerField(verbose_name='Всего этажей', blank=True, null=True)
    price = models.CharField(max_length=12, verbose_name='Цена')
    image = models.ImageField(upload_to='property_images/', verbose_name='Фото')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    class Meta:
        verbose_name = 'Объект недвижимости'
        verbose_name_plural = 'Объекты недвижимости'
        
    def __str__(self):
        return f"{self.title} - {self.address}"

class PropertyInspection(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='inspections', verbose_name='Объект')
    inspector = models.CharField(max_length=100, verbose_name='Инспектор')
    inspection_date = models.DateTimeField(auto_now_add=True, verbose_name='Дата инспекции')
    condition = models.TextField(verbose_name='Состояние объекта')
    estimated_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Оценочная стоимость')
    notes = models.TextField(verbose_name='Примечания', blank=True)
    
    class Meta:
        verbose_name = 'Инспекция объекта'
        verbose_name_plural = 'Инспекции объектов'
        
    def __str__(self):
        return f"Инспекция {self.property.title} - {self.inspection_date}"

class PropertyViewing(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='viewings', verbose_name='Объект')
    client_name = models.CharField(max_length=100, verbose_name='Имя клиента')
    client_phone = models.CharField(max_length=20, verbose_name='Телефон клиента')
    viewing_date = models.DateTimeField(verbose_name='Дата и время осмотра')
    notes = models.TextField(verbose_name='Примечания', blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата заявки')
    
    class Meta:
        verbose_name = 'Осмотр объекта'
        verbose_name_plural = 'Осмотры объектов'
        
    def __str__(self):
        return f"Осмотр {self.property.title} - {self.viewing_date}"

class Contract(models.Model):
    CONTRACT_TYPES = [
        ('sale', 'Договор купли-продажи'),
        ('purchase', 'Договор покупки'),
        ('rent', 'Договор аренды'),
    ]
    
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='contracts', verbose_name='Объект')
    client_name = models.CharField(max_length=100, verbose_name='Имя клиента')
    client_phone = models.CharField(max_length=20, verbose_name='Телефон клиента')
    contract_type = models.CharField(max_length=20, choices=CONTRACT_TYPES, verbose_name='Тип договора')
    contract_date = models.DateField(verbose_name='Дата договора')
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Сумма')
    commission = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Комиссия агентства')
    tax_paid = models.BooleanField(default=False, verbose_name='Налог уплачен')
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Сумма налога', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Договор'
        verbose_name_plural = 'Договоры'
        
    def __str__(self):
        return f"{self.get_contract_type_display()} - {self.property.title} - {self.contract_date}"