from django.db import models


class Story(models.Model):
    img = models.ImageField(upload_to="story")
    story_nom= models.CharField(max_length=100)

    def __str__(self):
        return self.story_nom


 


class Main_banner(models.Model):
    img = models.ImageField(upload_to="banner")
    banner_nomi = models.CharField(max_length=100)
    banner_tavsifi = models.TextField()

    def __str__(self):
        return self.banner_nomi



class Categoriya(models.Model):
    kino_categoriyasi = models.CharField(max_length=100)

    def __str__ (self):
        return self.kino_categoriyasi



class Janri(models.Model):
    janri = models.CharField(max_length=100)

    def __str__ (self):
        return self.janri


class Yili(models.Model):
    yil = models.CharField(max_length=100)

    def __str__ (self):
        return self.yil


class Mamlakati(models.Model):
    mamlakat = models.CharField(max_length=100)

    def __str__ (self):
        return self.mamlakat






class Movies(models.Model):
    kino_rasmi = models.ImageField(upload_to="kino")
    kino_nomi = models.CharField(max_length=100)
    kino_haqida_qisqacha = models.TextField()
    janri = models.ForeignKey(Janri, on_delete=models.CASCADE)
    yil = models.ForeignKey(Yili, on_delete=models.CASCADE)
    mamlakat = models.ForeignKey(Mamlakati, on_delete=models.CASCADE)
    kino_kategoriyasi = models.ForeignKey(Categoriya, on_delete=models.CASCADE)

    main_rejissior1 = models.ImageField(upload_to="rejissior", null='True')
    main_rejissior2 = models.ImageField(upload_to="rejissior", null='True')

    aktyor1 = models.ImageField(upload_to="aktyor", null='True')
    aktyor2 = models.ImageField(upload_to="aktyor", null='True')
    aktyor3 = models.ImageField(upload_to="aktyor", null='True')
    aktyor4 = models.ImageField(upload_to="aktyor", null='True')
    aktyor6 = models.ImageField(upload_to="aktyor", null='True')
    aktyor7 = models.ImageField(upload_to="aktyor", null='True')

    



    def __str__(self):
        return self.kino_nomi



class Violet(models.Model):
    violet_rasm1 = models.ImageField(upload_to="violet", null=True, blank=True)
    violet_matn1 = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.violet_matn1 