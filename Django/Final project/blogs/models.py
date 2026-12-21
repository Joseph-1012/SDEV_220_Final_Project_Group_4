from django.conf import settings
from django.db import models
from django.utils import timezone

#run the command for value, label, in Tags.tags:
#                      Tags.objects.get_or_create(name=value)
#in a python django terminal to create tags
class Tags(models.Model):

    tags = (("Freshmen", "Freshmen"),
            ("Sophomore", "Sophomore"),
            ("Junior", "Junior"),
            ("Senior", "Senior"),
            ("Computer Science Major", "Computer Science Major"),
            ("Art Major", "Arts Major"),
            ("Medical Major", "Medical Major"),
            ("Looking for Work", "Looking for Work"),
            ("3.5 GPA or Above", "3.5 GPA or above"))

    name = models.CharField(max_length=25, null=False, choices=tags)

    def __str__(self):
        return self.name


class Profile(models.Model):
    userName = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    currentCollege = models.CharField(max_length=40, blank=False)
    description = models.TextField()
    tags = models.ManyToManyField(Tags, blank=False, related_name='profiles')
    createDate = models.DateTimeField(default=timezone.now)

    def publish(self):
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        return str(self.userName)

    def approved_offers(self):
        return self.offers.filter(approved_offer=True)


class CompanyOffer(models.Model):
    offer = models.ForeignKey('blogs.Profile', on_delete=models.CASCADE, related_name='offers')
    companyName = models.CharField(max_length=50, blank=False)
    compConEM = models.CharField(max_length=50, blank=False)
    compConPhoNum = models.CharField(max_length=15, blank=False)
    compLoc = models.CharField(max_length=60, blank=False)
    text = models.TextField()
    createDate = models.DateTimeField(default=timezone.now)
    confirmation = models.BooleanField(default=False)

    def approve(self):
        self.confirmation = True
        self.save()

    def __str__(self):
        return self.text