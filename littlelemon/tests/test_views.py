from django.test import TestCase
from restaurant.models import Menu

class MenuViewTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.item1 = Menu.objects.create(title="Biryani", price=239, inventory=35)
        cls.item2 = Menu.objects.create(title="Pizza", price=399, inventory=20)

    def test_getall(self):
        response = self.client.get("/restaurant/menu/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 2)
        self.assertEqual(response.json()[0]["title"], self.item1.title)
        self.assertEqual(response.json()[1]["title"], self.item2.title)
