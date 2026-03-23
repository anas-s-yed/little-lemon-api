from django.test import TestCase
from restaurant.models import Menu

class MenuModelTest(TestCase):
    def test_get_item(self):
        item = Menu.objects.create(title="Biryani", price=239, inventory=35)
        self.assertEqual(str(item), "Biryani : 239")