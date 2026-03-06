from users.models import CustomUser

if not CustomUser.objects.filter(email='test@student.com').exists():
    user = CustomUser.objects.create_user(username='teststudent', email='test@student.com', password='testpass123')
    user.is_student = True
    user.save()
    print('Created test user: test@student.com / testpass123')
else:
    print('Test user already exists')
