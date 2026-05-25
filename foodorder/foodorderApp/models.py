from django.db import models

class MenuItem(models.Model):
    id = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='images/',null=True ,blank=True)

    def __str__(self):
        return self.name
    


class Customer(models.Model):
    email = models.EmailField()
    name = models.CharField(max_length=100)
    street = models.CharField(max_length=255)
    postal_code = models.CharField(max_length=20)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    items = models.JSONField()  # Store items as JSON (could be a list of item IDs or details)

    def __str__(self):
        return f"Order {self.id} by {self.customer.name}"