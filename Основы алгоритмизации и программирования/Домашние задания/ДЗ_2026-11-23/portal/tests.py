from django.test import TestCase
from django.contrib.auth.models import User
from .models import Course,Book,Author

class PortalTests(TestCase):
    def setUp(self):
        self.user=User.objects.create_user('player1',first_name='Алексей',password='demo-test-only')

    def test_guest(self):
        self.assertRedirects(self.client.get('/profile/'),'/login/?next=/profile/')

    def test_login(self):
        self.assertContains(self.client.post('/login/',dict(username='player1',password='bad')),'Неверный')
        self.assertContains(self.client.post('/login/',dict(username='player1',password='demo-test-only'),follow=True),'Алексей')
        self.assertRedirects(self.client.post('/logout/'),'/login/')

    def test_course(self):
        self.client.force_login(self.user)
        for n in (0,31,1,30):
            r=self.client.post('/courses/add/',dict(title='SQL',description='Базы',seats=n))
            self.assertEqual(r.status_code,302 if 1<=n<=30 else 200)
        self.assertEqual(Course.objects.count(),2)
        c=Course.objects.first()
        self.client.post(f'/courses/{c.pk}/edit/',dict(title='Git',description='Ветки',seats=3))
        c.refresh_from_db()
        self.assertEqual(c.title,'Git')
        self.client.post(f'/courses/{c.pk}/delete/')
        self.assertEqual(Course.objects.count(),1)

    def test_book(self):
        a=Author.objects.create(name='Лем')
        self.client.post('/books/add/',dict(title='Солярис',author=a.pk,year=1961))
        self.assertContains(self.client.get('/books/'),'Солярис')
        self.assertEqual(Book.objects.count(),1)

    def test_reader(self):
        User.objects.create_user('reader',password='local-test')
        response=self.client.post('/login/',dict(username='reader',password='local-test'),follow=True)
        self.assertContains(response,'Привет, reader!')
