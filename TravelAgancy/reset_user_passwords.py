from getpass import getpass
from django.contrib.auth.models import User

user = User.objects.get(username='admin')
user.set_password(getpass('New password: '))
user.save()