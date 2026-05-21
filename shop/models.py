

from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=255)

    class Meta:
        db_table = 'products' 

    def __str__(self):
        return self.title
























# class Category(models.Model):
#     name = models.CharField(max_length=50)

#     class Meta:
#         db_table = 'flower_shop_categories'

#     def __str__(self):
#         return self.name


# class User(models.Model):
#     name = models.CharField(max_length=100)
#     email = models.CharField(max_length=100, unique=True)
#     password = models.CharField(max_length=255)
#     role = models.CharField(max_length=20)

#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     class Meta:
#         db_table = 'flower_shop_users'

#     def __str__(self):
#         return self.name


# # class Product(models.Model):
# #     title = models.CharField(max_length=100)
# #     description = models.TextField()
# #     image = models.CharField(max_length=255)
# #     price = models.DecimalField(max_digits=10, decimal_places=2)

# #     category = models.ForeignKey(Category, on_delete=models.CASCADE)

# #     created_at = models.DateTimeField(auto_now_add=True)
# #     updated_at = models.DateTimeField(auto_now=True)
# class Product(models.Model):
#     title = models.CharField(max_length=100)
#     description = models.TextField()
#     image = models.CharField(max_length=255)
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     category = models.CharField(max_length=50)

#     class Meta:
#         db_table = 'products'

#     def __str__(self):
#         return self.title


#     class Meta:
#         # db_table = 'flower_shop_products'
#         db_table = 'products'

#     def __str__(self):
#         return self.title


# class Cart(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.IntegerField()

#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     class Meta:
#         db_table = 'flower_shop_cart'


# class Favourite(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)

#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         db_table = 'flower_shop_favourites'



# class Like(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)

#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         db_table = 'flower_shop_likes'


# class Review(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)

#     description = models.TextField()
#     rating = models.IntegerField(default=5)

#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         db_table = 'flower_shop_reviews'



# class Order(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)

#     total = models.DecimalField(max_digits=10, decimal_places=2)
#     deliveryMethod = models.CharField(max_length=50)
#     address = models.CharField(max_length=255)
#     paymentMethod = models.CharField(max_length=50)

#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         db_table = 'flower_shop_orders'



# class OrderItem(models.Model):
#     order = models.ForeignKey(Order, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)

#     quantity = models.IntegerField()
#     price = models.DecimalField(max_digits=10, decimal_places=2)

#     class Meta:
#         db_table = 'flower_shop_order_items'

# # class Category(models.Model):
# #     title = models.CharField(max_length=255)

# #     def __str__(self):
# #         return self.title