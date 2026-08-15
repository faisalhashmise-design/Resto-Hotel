from django.db import models


class ItemsList(models.Model):
    category_name = models.CharField(max_length=50)


    def __str__(self):
        return self.category_name

# Menu items
class Item(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()
    price = models.FloatField()
    image = models.ImageField(upload_to='items/')
    category = models.ForeignKey(ItemsList, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

# About us section
class AboutUs(models.Model):
    description = models.TextField()

    def __str__(self):
        return f"AboutUs #{self.id}"

# Customer feedback
class Feedback(models.Model):
    username = models.CharField(max_length=50)
    description = models.TextField()
    rating = models.IntegerField()
    Image = models.ImageField(upload_to='feedback/',  blank=True)

    def __str__(self):
        return f"{self.username} - {self.rating}/5"

# Table booking
class BookTable(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    number_of_people = models.IntegerField()
    date = models.DateField()

    def __str__(self):
        return f"{self.name} - {self.date}"
