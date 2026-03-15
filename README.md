# Biblioteca - Proyecto

Este proyecto es una plataforma de gestión bibliotecaria desarrollada en **Django 5.0**. Permite administrar autores, libros y préstamos, incluyendo un sistema de cálculo de multas automatizado.

## Requisitos para Evaluar
1. **Modelos:** Gestión de Autores, Libros y Préstamos (ORM).
2. **Seguridad:** Login obligatorio para ver préstamos personales.
3. **Lógica de Negocio:** Cálculo de multa de $1000 por día de retraso.
4. **Calidad:** 12 pruebas unitarias automatizadas (Tests).

## Instalación y Ejecución
1. Clonar o extraer el proyecto.
2. Crear entorno virtual: `python -m venv env`
3. Activar entorno: `.\env\Scripts\activate`
4. Instalar Django: `pip install django`
5. Ejecutar migraciones: `python manage.py migrate`
6. Crear superusuario: `python manage.py createsuperuser`
7. Iniciar servidor: `python manage.py runserver`

## Pruebas Automatizadas
Para verificar los 12 tests de calidad, ejecute:
```bash
python manage.py test