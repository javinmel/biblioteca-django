from django.test import TestCase
from django.contrib.auth.models import User
from .models import Autor, Libro

class ProyectoFinalTests(TestCase):
    def setUp(self):
        
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.autor = Autor.objects.create(nombre="Gabriel", apellido="García")
        self.libro = Libro.objects.create(
            titulo="Cien años de soledad",
            autor=self.autor,
            isbn="1234567890123",
            estado="disponible"
        )

  
    def test_01_creacion_autor(self):
        self.assertEqual(self.autor.nombre, "Gabriel")

    def test_02_str_autor(self):
        self.assertEqual(str(self.autor), f"{self.autor.apellido}, {self.autor.nombre}")

    def test_03_creacion_libro(self):
        self.assertEqual(self.libro.titulo, "Cien años de soledad")

    def test_04_isbn_longitud(self):
        self.assertEqual(len(self.libro.isbn), 13)

   
    def test_05_catalogo_carga(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_06_admin_existe(self):
        response = self.client.get('/admin/login/')
        self.assertEqual(response.status_code, 200)

    def test_07_uso_template_base(self):
        response = self.client.get('/')
        self.assertTemplateUsed(response, 'base.html')

    def test_08_acceso_privado_redirecciona(self):
      
        response = self.client.get('/prestamos/mis-prestamos/')
        self.assertEqual(response.status_code, 302)

    def test_09_login_carga(self):
        response = self.client.get('/accounts/login/')
        self.assertEqual(response.status_code, 200)

    def test_10_usuario_logueado_ve_prestamos(self):
        self.client.login(username='testuser', password='password123')
        response = self.client.get('/prestamos/mis-prestamos/')
        self.assertEqual(response.status_code, 200)

    
    def test_11_libro_esta_en_catalogo(self):
        response = self.client.get('/')
        self.assertContains(response, "Cien años de soledad")

    def test_12_relacion_libro_autor(self):
        self.assertEqual(self.libro.autor.nombre, "Gabriel")
